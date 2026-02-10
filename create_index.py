
from azure.search.documents.indexes import SearchIndexClient
from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes.models import SearchIndex, SimpleField, SearchFieldDataType

endpoint = "https://<service-name>.search.windows.net"
key = "<admin-key>"

client = SearchIndexClient(endpoint=endpoint, credential=AzureKeyCredential(key))

fields = [
    SimpleField(name="id", type=SearchFieldDataType.String, key=True),
    SimpleField(name="content", type=SearchFieldDataType.String, searchable=True)
]

index = SearchIndex(name="documents-index", fields=fields)
client.create_index(index)

print("Index created successfully")
