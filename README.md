# FastAPI Product Management API

A production-ready RESTful API built with **FastAPI** demonstrating advanced backend development practices including complex data validation, structured architecture, and comprehensive API design.

## Tech Stack

- **FastAPI** 
- **Pydantic v2** 
- **Python 3.10+** 
- **JSON Storage** 
##  Key Features Demonstrated

### 1. **Advanced Pydantic Validation**
- ✅ Custom field validators with business logic
- ✅ Model-level validators for cross-field validation
- ✅ Computed fields for derived properties
- ✅ Complex nested models (Product → Seller → Dimensions)
- ✅ Email validation with domain whitelisting
- ✅ URL validation for image and website links

### 2. **Professional API Design**
- ✅ RESTful endpoints (GET, POST, PUT, DELETE)
- ✅ Query parameters with validation (pagination, filtering, sorting)
- ✅ Path parameters with UUID validation
- ✅ Proper HTTP status codes (201 for creation, 404 for not found)
- ✅ Structured error handling with HTTPException

### 3. **Clean Architecture**
```
project/
├── main.py           # API routes and FastAPI app
├── schema/           # Pydantic models (data validation)
│   └── product.py
├── service/          # Business logic layer
│   └── products.py
└── data/             # Data persistence
    └── products.json
```

## 📋 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome endpoint |
| GET | `/products` | List all products with filtering & pagination |
| POST | `/product` | Create a new product |
| PUT | `/products/{product_id}` | Update existing product |
| DELETE | `/products/{product_id}` | Delete a product |



## Getting Started

### Installation
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn pydantic[email]
```

### Run the API
```bash
uvicorn main:app --reload
```

### Access Documentation
- **Swagger UI**: http://localhost:8000/docs



## Learning Outcomes

This project demonstrates proficiency in:
- Building scalable REST APIs with FastAPI
- Advanced data validation patterns
- Clean code architecture and separation of concerns
- Professional API design principles
- Error handling and status code management
- Type-safe Python development

---

**Built with ❤️ using FastAPI**
