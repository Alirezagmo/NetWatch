from database.database import session_local
from database.models import TrafficLog


class TrafficRepository:
    def add(self, data):
        session = session_local()

        try:
            traffic = TrafficLog(**data)
            session.add(traffic)
            session.commit()
            session.refresh(traffic)
            return traffic

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()

    def get_recent(self, limit=100):
        session = session_local()

        try:
            records = (
                session.query(TrafficLog)
                .order_by(TrafficLog.timestamp.desc())
                .limit(limit)
                .all()
            )
            return records

        finally:
            session.close()
