class NotificationError(Exception):
    def __init__(self, message, *args: object):
        super().__init__(message, *args)