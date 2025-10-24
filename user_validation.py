import re
from datetime import datetime


class UserValidation:
    @staticmethod
    def validate_email(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
        return re.match(pattern, email.strip()) is not None

    @staticmethod
    def validate_username(username: str) -> bool:
        if not username or not isinstance(username, str):
            return False
        pattern = r"^[A-Za-z0-9_]{3,20}$"
        return re.match(pattern, username) is not None

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        pattern = r"^(?:01[0,1,2,5][0-9]{8}|20(1[0,1,2,5][0-9]{8}))$"
        return re.match(pattern, phone) is not None

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if not national_id or not isinstance(national_id, str):
            return False
        if not re.match(r"^[0-9]{14}$", national_id):
            return False

        if national_id[0] not in ["2", "3"]:
            return False

        try:
            year = int(national_id[1:3])
            month = int(national_id[3:5])
            day = int(national_id[5:7])

            century = 1900 if national_id[0] == "2" else 2000
            full_year = century + year
            datetime(full_year, month, day)  
        except ValueError:
            return False

        governorate = int(national_id[7:9])
        if not (1 <= governorate <= 88):
            return False

        return True
