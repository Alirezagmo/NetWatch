from datetime import datetime, timedelta

from sqlalchemy import func

from database.database import Sessionlocal
from database.models import TrafficLog


class TrafficRepository:

    def add(self, data):

        session = Sessionlocal()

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

    # =====================================
    # Recent records
    # =====================================

    def get_recent(self, limit=100):

        session = Sessionlocal()

        try:

            return (
                session.query(TrafficLog)
                .order_by(TrafficLog.timestamp.desc())
                .limit(limit)
                .all()
            )

        finally:

            session.close()

    # =====================================
    # Statistics
    # =====================================

    def get_statistics(self, days=1):

        session = Sessionlocal()

        try:

            start_date = datetime.now() - timedelta(days=days)

            result = (
                session.query(
                    func.sum(TrafficLog.total_download).label("total_download"),
                    func.sum(TrafficLog.total_upload).label("total_upload"),
                    func.avg(TrafficLog.download_speed).label("avg_download"),
                    func.avg(TrafficLog.upload_speed).label("avg_upload"),
                    func.max(TrafficLog.download_speed).label("max_download"),
                    func.max(TrafficLog.upload_speed).label("max_upload"),
                    func.min(TrafficLog.download_speed).label("min_download"),
                    func.min(TrafficLog.upload_speed).label("min_upload"),
                )
                .filter(TrafficLog.timestamp >= start_date)
                .first()
            )

            return {
                "total_download": result.total_download or 0,
                "total_upload": result.total_upload or 0,
                "avg_download": result.avg_download or 0,
                "avg_upload": result.avg_upload or 0,
                "max_download": result.max_download or 0,
                "max_upload": result.max_upload or 0,
                "min_download": result.min_download or 0,
                "min_upload": result.min_upload or 0,
            }

        finally:

            session.close()
