from django.core.files.storage import FileSystemStorage
from django.db import connection
from django_tenants.files.storage import TenantFileSystemStorage


class CustomSchemaStorage(FileSystemStorage):

    def _get_backend(self):
        if connection.schema_name == 'public':
            return FileSystemStorage()
        return TenantFileSystemStorage()

    def save(self, name, content, max_length=None):
        return self._get_backend().save(name, content, max_length)

    def url(self, name):
        return self._get_backend().url(name)

    def generate_filename(self, name):
        return self._get_backend().generate_filename(name)

    def delete(self, name):
        self._get_backend().delete(name)