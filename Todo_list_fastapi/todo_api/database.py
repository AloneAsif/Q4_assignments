from typing import Dict, List, Optional
from datetime import datetime
from todo_api.schemas import Todo, TodoCreate, TodoUpdate


class TodoDatabase:
    def __init__(self):
        self.todos: Dict[int, Todo] = {}
        self.next_id = 1
    
    def create_todo(self, todo_create: TodoCreate) -> Todo:
        """Create a new todo item"""
        todo = Todo(
            id=self.next_id,
            title=todo_create.title,
            description=todo_create.description,
            completed=todo_create.completed,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        self.todos[self.next_id] = todo
        self.next_id += 1
        return todo
    
    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """Get a todo by ID"""
        return self.todos.get(todo_id)
    
    def get_all_todos(self) -> List[Todo]:
        """Get all todos"""
        return list(self.todos.values())
    
    def update_todo(self, todo_id: int, todo_update: TodoUpdate) -> Optional[Todo]:
        """Update a todo by ID"""
        if todo_id not in self.todos:
            return None
        
        todo = self.todos[todo_id]
        update_data = todo_update.model_dump(exclude_unset=True)
        
        # Update fields that are provided
        for field, value in update_data.items():
            setattr(todo, field, value)
        
        # Update the timestamp
        todo.updated_at = datetime.now()
        return todo
    
    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by ID"""
        if todo_id in self.todos:
            del self.todos[todo_id]
            return True
        return False


# Global instance of the database
db = TodoDatabase()