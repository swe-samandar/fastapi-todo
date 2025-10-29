import logging
from typing import Any
from sqlalchemy.exc import IntegrityError
from .models import Todo
from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

object_type_hint = Todo
object_type_hints = list[Todo] | list


class ORMBase:
    def __init__(self, model):
        self.model = model

    def get(self, db: Session, id: int):
        return db.query(self.model).filter(self.model.id == id).first()

    def create(self, db: Session, **object_data: dict):
        try:
            object_data = self.model(**object_data)
            db.add(object_data)
            db.commit()
            db.refresh(object_data)
            return object_data
        except IntegrityError:
            logging.info("Already added to the database")

        except Exception as e:
            logging.error(f"An error occurred {e}")


    def update(self, db: Session, id: int, **updated_data) -> object_type_hint:
        try:
            obj = db.query(self.model).get(id)

            if not obj:
                raise ValueError(f"{self.model.__name__} with ID {id} not found!")

            for key, value in updated_data.items():
                if hasattr(obj, key):
                    setattr(obj, key, value)

            db.commit()
            return obj

        except Exception as e:
            logging.error(f"An error occurred while updating {self.model.__name__}: {e}")
            raise # Re-raise the exception for handling outside the function

    def delete(self, db: Session, id: int) -> Any:
        try:
            obj = db.query(self.model).get(id)

            if obj is not None:
                db.delete(obj)
                db.commit()
                return True

        except Exception as e:
            logging.error(f"An error occurred: {e}")
            return False

    def all(self, db: Session):
        return db.query(self.model).all()

    def filter(self, db: Session, **filters) -> object_type_hints:
        try:
            query = db.query(self.model)

            conditions = []
            for key, value in filters.items():
                if hasattr(self.model, key):
                    conditions.append(getattr(self.model, key) == value)

            if 'logic' in filters and filters['logic'].lower() == 'or':
                query = query.filter(or_(*conditions))
            else:
                query = query.filter(and_(*conditions))

            return query.all()

        except Exception as e:
            logging.error(f"An error occurred while filtering {self.model.__name__}: {e}")
            raise # Re-raise the exception for handling outside the function

    def count(self, db: Session):
        return db.query(self.model).count()

    def get_or_create(self, db: Session, **data) -> object_type_hint:
        obj = self.get(db, data['id'])

        if obj is None:
            return self.create(db, **data)
        else:
            return obj

TodoDb = ORMBase(model=Todo)






















