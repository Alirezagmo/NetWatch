from sqlalchemy import Column, Integer, Float, BigInteger, String, DateTime
from datetime import datetime
from database.database import Base


class TrafficLog(Base):
    __tablename__ = "traffic_logs"

    id = Column(Integer, primary_key=True)

    timestamp = Column(DateTime, default=datetime.now)

    interface = Column(String(100))

    download_speed = Column(Float)

    upload_speed = Column(Float)

    total_download = Column(BigInteger)
