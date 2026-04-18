"""Group Model"""
from typing import List, Dict, Optional
from datetime import datetime
from src.models.user import User


class Group:
    """Represents a group for expense sharing"""
    
    _id_counter = 100
    
    def __init__(self, name: str, admin_id: int, description: str = ""):
        """
        Initialize a Group
        
        Args:
            name: Group name
            admin_id: User ID of the admin
            description: Group description
        """
        self.group_id = Group._id_counter
        Group._id_counter += 1
        self.name = name
        self.admin_id = admin_id
        self.description = description
        self.members: Dict[int, str] = {admin_id: "admin"}  # user_id -> role
        self.created_at = datetime.now()
        self.is_active = True
    
    def add_member(self, user_id: int, role: str = "member") -> bool:
        """Add a member to the group"""
        if user_id not in self.members:
            self.members[user_id] = role
            return True
        return False
    
    def remove_member(self, user_id: int) -> bool:
        """Remove a member from the group"""
        if user_id != self.admin_id and user_id in self.members:
            del self.members[user_id]
            return True
        return False
    
    def assign_role(self, user_id: int, role: str) -> bool:
        """Assign a role to a member"""
        if user_id in self.members and role in ["admin", "member"]:
            self.members[user_id] = role
            return True
        return False
    
    def get_members(self) -> List[int]:
        """Get list of member IDs"""
        return list(self.members.keys())
    
    def get_member_count(self) -> int:
        """Get number of members in group"""
        return len(self.members)
    
    def is_member(self, user_id: int) -> bool:
        """Check if user is a member of the group"""
        return user_id in self.members
    
    def get_details(self) -> dict:
        """Get group details as dictionary"""
        return {
            'group_id': self.group_id,
            'name': self.name,
            'admin_id': self.admin_id,
            'description': self.description,
            'members': self.members,
            'member_count': self.get_member_count(),
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'is_active': self.is_active
        }
    
    def __str__(self) -> str:
        return f"Group({self.group_id}, {self.name}, {self.get_member_count()} members)"
    
    def __repr__(self) -> str:
        return f"Group({self.name})"
