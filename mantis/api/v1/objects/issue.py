"""Sub object:
    - attachment.py
    - note.py
"""
from __future__ import annotations

from typing import Any, List, Union

from mantis.base import ObjectBase, ObjectManagerBase
from mantis.mixins import (
    ManagerBaseMixins,
    GetByCriteriaMixins
)
from .note import NoteManager


class IssueObj(ObjectBase):
    _repr_attrs = ['id', 'summary']

    def get_notes(self):
        """Retrieve notes (comments) for this issue."""
        return self.manager._child_manager_obj.get_by_crit({'id': self.id}, self)

    def get_attachments(self):
        """Retrieve file attachments for this issue (including decoded file contents)."""
        return self.manager.attachment_manager.get_issue_attachments(self.id, self)


class IssueManager(
        ManagerBaseMixins,
        GetByCriteriaMixins,
        ObjectManagerBase):
    _path = 'issues'
    _id_attr = 'id'
    _key_response = ('issues', )

    _mandatory_attr = (
        'id', 'summary', 'project')
    _optional_attr = (
        'description', 'steps_to_reproduce', 'additional_information',
        'category', 'reporter', 'handler', 'status', 'resolution',
        'view_state', 'priority', 'severity', 'reproducibility',
        'platform', 'os', 'os_build', 'version', 'target_version',
        'fixed_in_version', 'sticky', 'created_at', 'updated_at',
        'custom_fields', 'history', 'tags', 'attachments', 'notes',
        'relationships', 'due_date', 'eta', 'projection'
    )

    _readonly_attr = ('id', 'created_at', 'updated_at')

    _obj_cls = IssueObj
    _parent_id_attr = 'id'

    _child_manager_cls = NoteManager

    _fixed_criteria = None

    @property
    def attachment_manager(self):
        """Get or initialize the attachment manager."""
        if not hasattr(self, '_attachment_manager_obj'):
            from .attachment import AttachmentManager
            self._attachment_manager_obj = AttachmentManager(self.request, self)
        return self._attachment_manager_obj
