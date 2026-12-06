"""Sub object:
    - issue.py"""

from typing import Optional
from mantis.base import ObjectBase, ObjectManagerBase
from mantis.mixins import ManagerBaseMixins
from mantis.api.v1.objects.issue import IssueManager


class ProjectObj(ObjectBase):
    _repr_attrs = ('id', 'name', 'enabled')

    @property
    def issue_manager(self):
        return self.manager._child_manager_obj

    def get_issues(self, page_size: Optional[int] = None, page: Optional[int] = None):
        """Retrieve issues belonging to this project with optional pagination.

        Args:
            page_size (int, optional): Number of issues per page. Defaults to None.
            page (int, optional): Page number to retrieve (1-based). Defaults to None.

        Returns:
            ObjectListManager: List of IssueObj instances.
        """
        crit = {'project_id': self.id}
        if page_size is not None:
            crit['page_size'] = page_size
        if page is not None:
            crit['page'] = page
        return self.manager._child_manager_obj.get_by_crit(crit, _parent=self)


class ProjectManager(
    ManagerBaseMixins,
    ObjectManagerBase
):
    _path = 'projects'
    _id_attr = 'id'
    _key_response = ('projects', )
    # TODO: Review mandatory, optional and readonly attributes
    _mandatory_attr = ('id', 'name', 'enabled')
    _optional_attr = (
        'status', 'description', 'view_state', 'categories', 'inherit_global',
        'access_level',  'custom_fields', 'versions'
    )
    _readonly_attr = ('id',)

    _obj_cls = ProjectObj
    _child_manager_cls = IssueManager
