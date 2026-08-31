from sqlalchemy import Column, Integer, Float, BigInteger, String, DateTime
from datetime import datetime
from database.database import Base


class TrafficLog(Base):
    __tablename__ = "traffic_logs"

    id = Column(Integer, primary_key=True,autoincrement=True)

    timestamp = Column(DateTime, default=datetime.now,nullable=False)

    interface = Column(String(100),nullable=False)

    download_speed = Column(Float,nullable=False)

    upload_speed = Column(Float,nullable=False)

    total_download = Column(BigInteger, nullable=False)
    
    total_upload = Column(BigInteger, nullable=False)
