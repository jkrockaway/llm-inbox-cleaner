from unittest.mock import Mock, patch
from app.labels import LabelManager, apply_label, archive_email, get_or_create_label


#
def test_get_or_create_label_returns_existing_label_id():
    service = Mock()
    labels_resource = service.users.return_value.labels.return_value
    labels_resource.list.return_value.execute.return_value = {
        "labels": [
            {"name": "Finance", "id": "label-finance"},
        ]
    }

    label_id = get_or_create_label(service, "Finance")

    assert label_id == "label-finance"
    labels_resource.create.assert_not_called()


#
def test_get_or_create_label_creates_label_when_missing():
    service = Mock()
    labels_resource = service.users.return_value.labels.return_value
    labels_resource.list.return_value.execute.return_value = {"labels": []}
    labels_resource.create.return_value.execute.return_value = {"id": "new-label-id"}

    label_id = get_or_create_label(service, "Housing")

    assert label_id == "new-label-id"
    labels_resource.create.assert_called_once_with(
        userId="me",
        body={"name": "Housing"},
    )


#
def test_label_manager_caches_label_ids():
    service = Mock()

    with patch(
        "app.labels.get_or_create_label", return_value="label-finance"
    ) as mock_get:
        manager = LabelManager(service)

        first = manager.get_label_id("Finance")
        second = manager.get_label_id("Finance")

    assert first == "label-finance"
    assert second == "label-finance"
    mock_get.assert_called_once_with(service, "Finance")


#
def test_apply_label_modifies_message_with_label_id():
    service = Mock()
    messages_resource = service.users.return_value.messages.return_value

    apply_label(service, "message-123", "label-123")

    messages_resource.modify.assert_called_once_with(
        userId="me",
        id="message-123",
        body={"addLabelIds": ["label-123"]},
    )
    messages_resource.modify.return_value.execute.assert_called_once()


#
def test_archive_email_removes_inbox_label():
    service = Mock()
    messages_resource = service.users.return_value.messages.return_value

    archive_email(service, "message-123")

    messages_resource.modify.assert_called_once_with(
        userId="me",
        id="message-123",
        body={"removeLabelIds": ["INBOX"]},
    )
    messages_resource.modify.return_value.execute.assert_called_once()
