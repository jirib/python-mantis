"""Sub object for MantisBT issue attachments."""
from __future__ import annotations

import base64
from typing import Any, List, Union

from mantis.base import ObjectBase, ObjectManagerBase
from mantis.mixins import ManagerBaseMixins, GetByCriteriaMixins


class AttachmentObj(ObjectBase):
    """Represents a MantisBT file attachment."""
    _repr_attrs = ['id', 'filename', 'size']

    def get_content_bytes(self) -> bytes:
        """Returns the decoded attachment file content as raw bytes.

        If content is present (base64 encoded from /api/rest/issues/{id}/files),
        it is decoded and returned.
        """
        content = getattr(self, 'content', None)
        if content:
            return base64.b64decode(content)
        return b''

    def save_to_file(self, dest_path: str) -> int:
        """Saves the decoded attachment to a local file path.

        Args:
            dest_path (str): Local filesystem path to save file to.

        Returns:
            int: Number of bytes written.
        """
        data = self.get_content_bytes()
        with open(dest_path, 'wb') as f:
            f.write(data)
        return len(data)


class AttachmentManager(
    ManagerBaseMixins,
    GetByCriteriaMixins,
    ObjectManagerBase
):
    """Manager for issue file attachments."""
    _path = 'issues'
    _id_attr = 'id'
    _key_response = ('files', )

    _mandatory_attr = ('id', 'filename')
    _optional_attr = (
        'size', 'content_type', 'reporter', 'created_at', 'content', 'download_url'
    )

    _readonly_attr = ('id', 'created_at')

    _obj_cls = AttachmentObj
    _parent_id_attr = 'id'

    def get_issue_attachments(
        self,
        issue_id: int,
        _parent: Union[ObjectBase, None] = None
    ) -> List[AttachmentObj]:
        """Retrieves all file attachments for an issue (including base64 content).

        Args:
            issue_id (int): Mantis issue ID.
            _parent (ObjectBase, optional): Parent issue object. Defaults to None.

        Returns:
            List[AttachmentObj]: List of attachment objects with decoded file contents.
        """
        return self._get(f'issues/{issue_id}/files', _parent=_parent)

    def get_by_file_id(
        self,
        issue_id: int,
        file_id: int,
        _parent: Union[ObjectBase, None] = None
    ) -> AttachmentObj:
        """Retrieves a single attachment by issue ID and file ID."""
        return self._get(f'issues/{issue_id}/files/{file_id}', _parent=_parent)[0]
