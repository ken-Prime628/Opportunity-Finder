from django.apps import AppConfig


class OppoappConfig(AppConfig):
    name = 'oppoapp'
    
    def ready(self):
        """Initialize signals when app is ready"""
        import oppoapp.signals
