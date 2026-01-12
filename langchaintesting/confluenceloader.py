#pip install langchain-community atlassian-python-api

from langchain_community.document_loaders import ConfluenceLoader

# Initialize the loader
loader = ConfluenceLoader(
    url="https://yoursite.atlassian.com/wiki",  # Confluence base URL
    username="<your-username>",                # Username or email
    api_key="<your-api-token>",                # API token (for Cloud) or PAT (for Server)
    space_key="YOUR_SPACE_KEY",                # Load all pages in this space
    include_attachments=True,                  # Extract text from attachments
    limit=50,                                  # Max pages per batch
    max_pages=500                              # Total pages to retrieve
)

# Load and process documents
documents = loader.load()

#for single document load
# loader = ConfluenceLoader(
#     url="https://yoursite.atlassian.com/wiki",
#     username="user@example.com",
#     api_key="your-cloud-token",
#     page_ids=["123456", "789012"]  # Specific page IDs
# )
# documents = loader.load()