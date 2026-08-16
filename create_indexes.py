import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import PayloadSchemaType

load_dotenv()

client = QdrantClient(
    url=os.getenv("QDRANT_HOST"),
    api_key=os.getenv("QDRANT_API_KEY"),
    prefer_grpc=False,
)

COLLECTION = os.getenv("COLLECTION_NAME", "youtube_chunks")

indexes = [
    ("video_id",        PayloadSchemaType.KEYWORD),
    ("channel",         PayloadSchemaType.KEYWORD),
    ("language",        PayloadSchemaType.KEYWORD),
    ("published_date",  PayloadSchemaType.KEYWORD),
    ("timestamp_start", PayloadSchemaType.FLOAT),
]

for field, schema in indexes:
    client.create_payload_index(
        collection_name=COLLECTION,
        field_name=field,
        field_schema=schema,
    )
    print(f"✓ Index created: {field} ({schema})")

# Verify
info = client.get_collection(COLLECTION)
print(f"\nPayload schema: {info.payload_schema}")