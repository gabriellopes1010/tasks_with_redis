"""
Responsible module for custom response
"""
from typing import Optional, Any, Dict


class CustomResponse:
    """
    Class Custom response for facades and services
    layers
    """

    @staticmethod
    def success(message: Optional[str] = None, data: Any = None) -> Dict[str, Any]:
        """
        Method responsible for success response in business logic
        """
        return {
            "status": "success",
            "message": message,
            "data": data
        }

    @staticmethod
    def failure(message: Optional[str] = None, data: Any = None) -> Dict[str, Any]:
        """
        Method resṕonsible for failure responses in business logic
        :param message:
        :param data:
        :return:
        """
        return {
            "status": "failure",
            "message": message,
            "data": data
        }