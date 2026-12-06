"""Unit tests for MantisBT REST API enhancements."""
import base64
import os
import tempfile
import unittest

from mantis.client import MantisBT
from mantis.api.v1.objects.attachment import AttachmentObj, AttachmentManager
from mantis.api.v1.objects.issue import IssueObj, IssueManager
from mantis._requests.mantis_requests import MantisRequests


class TestMantisEnhancements(unittest.TestCase):

    def test_bearer_authorization_header(self):
        req = MantisRequests('http://localhost:8989/api/rest', 'my_token_secret', timeout=10)
        headers = req.get_http_header()
        self.assertEqual(headers.get('Authorization'), 'Bearer my_token_secret')

    def test_bearer_authorization_header_already_prefixed(self):
        req = MantisRequests('http://localhost:8989/api/rest', 'Bearer my_token_secret', timeout=10)
        headers = req.get_http_header()
        self.assertEqual(headers.get('Authorization'), 'Bearer my_token_secret')

    def test_client_initialization_includes_attachments(self):
        client = MantisBT('http://localhost:8989/', 'test_token')
        self.assertTrue(hasattr(client, 'attachments'))
        self.assertIsInstance(client.attachments, AttachmentManager)

    def test_attachment_content_decoding_and_save(self):
        test_bytes = b"Hello, MantisBT Attachment!"
        b64_content = base64.b64encode(test_bytes).decode('ascii')

        raw_data = {
            'id': 42,
            'filename': 'test.txt',
            'size': len(test_bytes),
            'content': b64_content
        }

        att = AttachmentObj(manager=None, attrs=raw_data)
        self.assertEqual(att.id, 42)
        self.assertEqual(att.filename, 'test.txt')
        self.assertEqual(att.get_content_bytes(), test_bytes)

        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp_path = tmp.name

        try:
            bytes_written = att.save_to_file(tmp_path)
            self.assertEqual(bytes_written, len(test_bytes))
            with open(tmp_path, 'rb') as f:
                self.assertEqual(f.read(), test_bytes)
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    def test_issue_manager_attributes(self):
        self.assertIn('version', IssueManager._optional_attr)
        self.assertIn('os', IssueManager._optional_attr)
        self.assertIn('tags', IssueManager._optional_attr)
        self.assertIn('attachments', IssueManager._optional_attr)
        self.assertIn('steps_to_reproduce', IssueManager._optional_attr)
        self.assertNotIn('steps_to_reproduce', IssueManager._mandatory_attr)


if __name__ == '__main__':
    unittest.main()
