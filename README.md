# Mergado Flask App Template

A production-ready Flask application template for building integrations with the Mergado Store platform. This boilerplate provides OAuth authentication, modular architecture, comprehensive logging, error handling, and deployment-ready configuration.

## 🚀 Features

- **OAuth 2.0 Integration**: Complete Mergado authentication flow with automatic token refresh
- **Modular Architecture**: Clean separation of concerns with reusable components
- **Type-Safe Configuration**: Pydantic-based settings management
- **Structured Logging**: JSON logging for production with human-readable format for development
- **Error Handling**: Comprehensive error middleware with user-friendly templates
- **Testing Suite**: Pytest with coverage reporting
- **Docker Deployment**: Multi-stage builds with security best practices
- **CI/CD Ready**: GitHub Actions pipeline with automated testing and deployment

## 📁 Project Structure

```
mergado_app/
├── app/                    # Core application package
│   ├── __init__.py
│   ├── auth/              # OAuth authentication
│   │   └── oauth.py
│   ├── routes/            # Route definitions
│   │   └── main.py
│   ├── services/          # Business logic services
│   ├── middleware/        # Middleware components
│   │   ├── logging.py
│   │   └── error_handlers.py
│   ├── templates/         # Jinja2 templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── dashboard.html
│   │   └── errors/
│   └── static/            # Static assets (CSS, JS)
├── tests/                 # Test suite
│   ├── test_auth.py
│   ├── test_middleware.py
│   └── test_services.py
├── config.py              # Flask app configuration
├── settings.py            # Pydantic settings
├── main.py                # Application entrypoint
├── requirements.txt       # Python dependencies
├── Dockerfile             # Multi-stage Docker build
├── render.yaml            # Render deployment config
├── pytest.ini            # Test configuration
└── README.md
```

## 🛠️ Quick Start

### Prerequisites

- Python 3.9+
- Docker (for containerized deployment)
- GitHub account (for CI/CD)

### Local Development

1. **Clone and setup:**
   ```bash
   git clone <your-repo-url>
   cd mergado_app
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Environment configuration:**
   ```bash
   cp .env.example .env  # Create from template
   ```

   Edit `.env` with your Mergado credentials:
   ```env
   MERGADO_CLIENT_ID=your_client_id
   MERGADO_CLIENT_SECRET=your_client_secret
   MERGADO_REDIRECT_URI=http://localhost:5000/callback
   FLASK_SECRET_KEY=your_secret_key
   FLASK_ENV=development
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

   Visit `http://localhost:5000` to see the application.

### Docker Development

```bash
docker build -t mergado-app .
docker run -p 5000:5000 --env-file .env mergado-app
```

## 🔐 Mergado OAuth Setup

### 1. Register Your App

1. Go to [Mergado Developer Portal](https://app.mergado.com/developers)
2. Create a new application
3. Set redirect URI to: `http://localhost:5000/callback` (local) or your production URL

### 2. Configure Environment

Add your OAuth credentials to `.env`:

```env
MERGADO_CLIENT_ID=your_app_client_id
MERGADO_CLIENT_SECRET=your_app_client_secret
MERGADO_REDIRECT_URI=http://localhost:5000/callback
```

### 3. Authentication Flow

The app handles the complete OAuth flow:

1. User clicks "Connect with Mergado"
2. Redirected to Mergado for authorization
3. Returns with authorization code
4. Tokens are exchanged and stored in session
5. Automatic token refresh when expired

## 🧪 Testing

Run the test suite with coverage:

```bash
pytest --cov=app --cov-report=html
```

View coverage report in `htmlcov/index.html`.

### Test Structure

- **Unit Tests**: `tests/test_*.py`
- **OAuth Tests**: Authentication flow and token management
- **Middleware Tests**: Logging and error handling
- **Integration Tests**: End-to-end request flows

## 🚀 Deployment

### Render Deployment

1. **Connect Repository:**
   - Create a new Render service
   - Connect your GitHub repository
   - Select "Docker" as runtime

2. **Environment Variables:**
   Set these in Render dashboard:
   ```
   FLASK_ENV=production
   MERGADO_CLIENT_ID=your_production_client_id
   MERGADO_CLIENT_SECRET=your_production_client_secret
   MERGADO_REDIRECT_URI=https://your-app.render.com/callback
   FLASK_SECRET_KEY=generate_a_secure_random_key
   ```

3. **Deploy:**
   Render will automatically build and deploy on git push.

### Manual Docker Deployment

```bash
# Build and run
docker build -t mergado-app .
docker run -p 5000:5000 -e FLASK_ENV=production mergado-app
```

## 📊 Logging

### Development Mode
- Human-readable console output
- Request timing and errors logged

### Production Mode
- JSON structured logging
- Request IDs for tracing
- Error details with stack traces

### Log Format Configuration

Set in `.env`:
```env
LOG_LEVEL=INFO
LOG_FORMAT=json  # or 'text'
```

## 🛡️ Security Features

- **OAuth 2.0**: Secure token-based authentication
- **CSRF Protection**: Flask-WTF integration ready
- **Secure Headers**: CORS and security headers
- **Input Validation**: Pydantic models for data validation
- **Non-root Container**: Docker runs as non-privileged user

## 🔧 Extending the Application

### Adding New Routes

1. Create route files in `app/routes/`:
   ```python
   # app/routes/api.py
   from flask import Blueprint, jsonify
   from app.auth.oauth import require_auth

   api_bp = Blueprint('api', __name__, url_prefix='/api')

   @api_bp.route('/shops')
   @require_auth
   def get_shops():
       # Fetch shops from Mergado API
       return jsonify({'shops': []})
   ```

2. Register in `config.py`:
   ```python
   from app.routes.api import api_bp
   app.register_blueprint(api_bp)
   ```

### Adding Services

Create business logic in `app/services/`:
```python
# app/services/mergado_api.py
import requests
from app.auth.oauth import oauth

class MergadoAPI:
    def get_shops(self):
        access_token = oauth.get_valid_access_token()
        response = requests.get(
            f"{oauth.api_base_url}/shops",
            headers={"Authorization": f"Bearer {access_token}"}
        )
        return response.json()
```

### Adding Middleware

Extend `app/middleware/` for custom functionality:
```python
# app/middleware/rate_limiting.py
from flask import g, request
import time

def rate_limit_check():
    # Implement rate limiting logic
    pass
```

### Database Integration

Replace SQLite with your preferred database:

1. Update `requirements.txt`:
   ```
   Flask-SQLAlchemy==2.5.1
   psycopg2-binary==2.9.5  # For PostgreSQL
   ```

2. Configure in `settings.py`:
   ```python
   database_url: str = os.getenv("DATABASE_URL", "postgresql://...")
   ```

3. Initialize in `config.py`:
   ```python
   from flask_sqlalchemy import SQLAlchemy
   db = SQLAlchemy(app)
   ```

## 📈 Monitoring & Health Checks

### Health Endpoint
```
GET /health
```
Returns application health status.

### Debug Endpoint (Development Only)
```
GET /debug
```
Shows configuration and environment info.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Write tests for your changes
4. Ensure all tests pass: `pytest`
5. Format code: `black . && isort .`
6. Commit changes: `git commit -m 'Add amazing feature'`
7. Push to branch: `git push origin feature/amazing-feature`
8. Open a Pull Request

## 📝 Code Quality

- **Linting**: `flake8`
- **Formatting**: `black` and `isort`
- **Type Hints**: Full type annotation support
- **Testing**: 80%+ code coverage required
- **Documentation**: Inline comments and docstrings

## 🐛 Troubleshooting

### Common Issues

**OAuth redirect URI mismatch:**
- Ensure redirect URI in Mergado app settings matches your environment

**Token refresh failures:**
- Check network connectivity to Mergado API
- Verify client credentials are correct

**Docker build failures:**
- Clear Docker cache: `docker system prune -a`
- Check Python version compatibility

### Debug Mode

Enable debug logging:
```env
LOG_LEVEL=DEBUG
FLASK_DEBUG=true
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Flask](https://flask.palletsprojects.com/) - The web framework
- [Mergado](https://www.mergado.com/) - E-commerce automation platform
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation
- [Render](https://render.com/) - Cloud deployment platform

---

Built with ❤️ for the Mergado developer community.
# Mergado Flask App - Deployed Successfully! 🚀
