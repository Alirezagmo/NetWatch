from database.database import session_local
from database.models import TrafficLog


class TrafficRepository:
    def add(self, data):
        session = session_local()

        try:
            traffic = TrafficLog(**data)
            session.add(traffic)
            session.commit()

        finally:
            session.close()
