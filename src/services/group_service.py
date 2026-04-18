"""Group Service for managing groups"""
from typing import List, Optional, Dict
from src.models.group import Group
from src.utils.validator import Validator


class GroupService:
    """Service for managing groups"""
    
    def __init__(self):
        """Initialize GroupService"""
        self.groups: Dict[int, Group] = {}
    
    def create_group(self, name: str, admin_id: int, description: str = "") -> Optional[Group]:
        """
        Create a new group
        
        Args:
            name: Group name
            admin_id: User ID of the admin
            description: Group description
            
        Returns:
            Group object if successful, None otherwise
        """
        if not Validator.validate_string(name, 1, 255):
            raise ValueError("Invalid group name")
        
        if not Validator.validate_string(description, 0, 500):
            raise ValueError("Invalid description")
        
        group = Group(name, admin_id, description)
        self.groups[group.group_id] = group
        return group
    
    def get_group(self, group_id: int) -> Optional[Group]:
        """Get group by ID"""
        return self.groups.get(group_id)
    
    def get_all_groups(self) -> List[Group]:
        """Get all groups"""
        return list(self.groups.values())
    
    def get_user_groups(self, user_id: int) -> List[Group]:
        """Get all groups a user is member of"""
        return [g for g in self.groups.values() 
                if g.is_member(user_id) and g.is_active]
    
    def add_member_to_group(self, group_id: int, user_id: int, role: str = "member") -> bool:
        """Add member to group"""
        group = self.get_group(group_id)
        if group:
            return group.add_member(user_id, role)
        return False
    
    def remove_member_from_group(self, group_id: int, user_id: int) -> bool:
        """Remove member from group"""
        group = self.get_group(group_id)
        if group:
            return group.remove_member(user_id)
        return False
    
    def assign_role_to_member(self, group_id: int, user_id: int, role: str) -> bool:
        """Assign role to a member"""
        group = self.get_group(group_id)
        if group:
            return group.assign_role(user_id, role)
        return False
    
    def is_member_of_group(self, group_id: int, user_id: int) -> bool:
        """Check if user is member of group"""
        group = self.get_group(group_id)
        return group.is_member(user_id) if group else False
    
    def get_group_members(self, group_id: int) -> List[int]:
        """Get members of a group"""
        group = self.get_group(group_id)
        return group.get_members() if group else []
    
    def get_group_details(self, group_id: int) -> Optional[dict]:
        """Get group details"""
        group = self.get_group(group_id)
        return group.get_details() if group else None
    
    def delete_group(self, group_id: int) -> bool:
        """Soft delete group"""
        group = self.get_group(group_id)
        if group:
            group.is_active = False
            return True
        return False
