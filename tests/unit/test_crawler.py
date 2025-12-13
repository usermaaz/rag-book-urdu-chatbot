import pytest
from unittest.mock import patch, Mock
import requests
from ingest.crawler import crawl

@patch('requests.get')
def test_crawl_success(mock_get):
    """
    Tests that the crawler can successfully crawl a simple page.
    """
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.content = '<html><body><article><h1>Test Page</h1><p>This is a test.</p></article></body></html>'
    mock_get.return_value = mock_response

    pages = crawl('http://test.com')
    assert len(pages) == 1
    assert pages[0]['url'] == 'http://test.com'
    assert 'Test Page' in pages[0]['content']
    assert 'This is a test.' in pages[0]['content']

@patch('requests.get')
def test_crawl_finds_links(mock_get):
    """
    Tests that the crawler can find and follow links.
    """
    mock_response1 = Mock()
    mock_response1.status_code = 200
    mock_response1.content = '<html><body><article><h1>Page 1</h1><a href="/page2">Page 2</a></article></body></html>'
    
    mock_response2 = Mock()
    mock_response2.status_code = 200
    mock_response2.content = '<html><body><article><h1>Page 2</h1></article></body></html>'

    mock_get.side_effect = [mock_response1, mock_response2]

    pages = crawl('http://test.com')
    assert len(pages) == 2
    assert pages[0]['url'] == 'http://test.com'
    assert pages[1]['url'] == 'http://test.com/page2'

@patch('requests.get')
def test_crawl_request_error(mock_get):
    """
    Tests that the crawler handles request errors gracefully.
    """
    mock_get.side_effect = requests.exceptions.RequestException("Test error")

    pages = crawl('http://test.com')
    assert len(pages) == 0
