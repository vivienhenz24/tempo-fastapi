# Tempo FastAPI

A modern FastAPI application with MongoDB integration and clean project structure.

## Features

- ✨ FastAPI framework with automatic API documentation
- 🗄️ MongoDB database with Motor (async driver)
- 🔧 CORS middleware configured
- 📝 Pydantic models for data validation
- 🏗️ Clean project structure with organized modules
- 🚀 Ready-to-run CRUD endpoints with pagination
- ⚡ Async/await support throughout

## Project Structure

```
tempo-fastapi/
├── app/
│   ├── __init__.py
│   ├── core/          # Core functionality (config, security, etc.)
│   ├── models/        # Database models
│   ├── routers/       # API route handlers
│   └── schemas/       # Pydantic schemas
├── tests/             # Test files
├── main.py           # FastAPI application entry point
├── requirements.txt  # Python dependencies
└── README.md
```

## Prerequisites

- Python 3.8+
- MongoDB (local installation or MongoDB Atlas)

## Quick Start

### 1. Setup MongoDB

**Option A: Local MongoDB**
```bash
# Install MongoDB (macOS with Homebrew)
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb/brew/mongodb-community

# Or with Docker
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

**Option B: MongoDB Atlas (Cloud)**
1. Create account at [MongoDB Atlas](https://www.mongodb.com/atlas)
2. Create a free cluster
3. Get connection string

### 2. Environment Configuration

Create a `.env` file in the project root:
```bash
# MongoDB Configuration
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=tempo_fastapi_db

# Application Settings
APP_NAME="Tempo FastAPI"
DEBUG=True
```

For MongoDB Atlas, use your connection string:
```bash
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
```

### 3. Install Dependencies

Create a virtual environment and install the required packages:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Run the Application

```bash
# Run with uvicorn directly
uvicorn main:app --reload

# Or run the main.py file
python main.py
```

The application will start on `http://localhost:8000`

### 5. Explore the API

- **API Documentation**: Visit `http://localhost:8000/docs` for interactive Swagger UI
- **Alternative Documentation**: Visit `http://localhost:8000/redoc` for ReDoc interface
- **Health Check**: `GET http://localhost:8000/health`

## API Endpoints

### Basic Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check with database status

### Items CRUD

- `GET /items` - Get all items (with pagination)
  - Query parameters: `page` (default: 1), `size` (default: 10, max: 100)
- `GET /items/{item_id}` - Get specific item by MongoDB ObjectId
- `POST /items` - Create new item
- `PUT /items/{item_id}` - Update existing item (partial updates supported)
- `DELETE /items/{item_id}` - Delete item

### Example Requests

**Create a new item:**
```bash
curl -X POST "http://localhost:8000/items" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Example Item",
    "description": "This is an example item",
    "price": 29.99,
    "is_available": true
  }'
```

**Get items with pagination:**
```bash
curl "http://localhost:8000/items?page=1&size=5"
```

**Update an item (partial):**
```bash
curl -X PUT "http://localhost:8000/items/{item_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 24.99,
    "is_available": false
  }'
```

## Development

### Adding New Routes

1. Create a new router in `app/routers/`
2. Import and include it in `main.py`

### Adding Database Support

1. Install database dependencies (e.g., `sqlalchemy`, `psycopg2`)
2. Configure database in `app/core/`
3. Create models in `app/models/`
4. Update schemas in `app/schemas/`

### Environment Variables

Consider using environment variables for configuration:
- Database URL
- Secret keys
- API configurations

## Production Deployment

For production deployment, consider:

1. Using a production ASGI server like Gunicorn with Uvicorn workers
2. Setting up proper CORS origins
3. Adding authentication and authorization
4. Using a proper database instead of in-memory storage
5. Adding logging and monitoring
6. Setting up environment-specific configurations

## License

This project is open source and available under the MIT License.
