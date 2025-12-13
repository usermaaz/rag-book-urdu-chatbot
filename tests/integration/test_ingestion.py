import pytest
from unittest.mock import patch, Mock
from ingest.ingest_run import run_ingestion

@patch('ingest.qdrant_uploader.QdrantClient')
@patch('ingest.embedder.cohere.Client')
@patch('ingest.crawler.requests.get')
def test_ingestion_pipeline(mock_get, mock_cohere_client, mock_qdrant_client):
    """
    Tests the entire ingestion pipeline with mock data.
    """
    # Mock requests.get
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.content = '<html><body><article><h1>Test Page</h1><p>This is a test.</p></article></body></html>'
    mock_get.return_value = mock_response

    # Mock cohere.Client
    mock_cohere_instance = mock_cohere_client.return_value
    mock_embed_response = Mock()
    mock_embed_response.embeddings = [[0.1, 0.2, 0.3]]
    mock_cohere_instance.embed.return_value = mock_embed_response

    # Mock qdrant_client
    mock_qdrant_instance = mock_qdrant_client.return_value
    mock_qdrant_instance.collection_exists.return_value = False

    # Run the ingestion pipeline
    run_ingestion('http://test.com')

    # Assert that the mocks were called
    mock_get.assert_called()
    mock_cohere_client.assert_called()
    mock_cohere_instance.embed.assert_called()
    mock_qdrant_client.assert_called()
    mock_qdrant_instance.create_collection.assert_called()
    mock_qdrant_instance.upsert.assert_called()
