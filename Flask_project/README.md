<<<<<<< HEAD
# Flask Travel Checklist Application

A flexible Flask web application for creating and managing travel checklists using Google's Gemini AI.

## Features

- 🧳 AI-powered travel checklist generation
- 📱 Responsive web interface
- 🔐 User authentication system
- 💾 SQLite database storage
- 🎨 Modern CSS styling
- 🔧 Flexible configuration system

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Google AI API key (for Gemini integration)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Flask_project-master
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

1. Copy the environment template:
   ```bash
   copy env.example .env
   ```

2. Edit `.env` file with your configuration:
   ```env
   # Flask Application Configuration
   FLASK_ENV=development
   FLASK_DEBUG=True
   FLASK_HOST=127.0.0.1
   FLASK_PORT=5000

   # Security
   SECRET_KEY=your-super-secret-key-change-this-in-production

   # Database Configuration
   DATABASE_URL=sqlite:///app.db

   # Google AI Configuration
   GOOGLE_API_KEY=your-google-api-key-here

   # Production Settings
   SESSION_COOKIE_SECURE=False
   ```

### 5. Get Google AI API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Add the API key to your `.env` file

## Running the Application

### Development Mode

```bash
python run.py
```

The application will start on `http://127.0.0.1:5000`

### Production Mode

```bash
# Set environment variables
set FLASK_ENV=production
set FLASK_DEBUG=False

# Run the application
python run.py
```

### Using Environment Variables

You can also set environment variables directly:

```bash
# Windows
set FLASK_HOST=0.0.0.0
set FLASK_PORT=8080
python run.py

# macOS/Linux
FLASK_HOST=0.0.0.0 FLASK_PORT=8080 python run.py
```

## Project Structure

```
Flask_project-master/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models.py            # Database models
│   ├── routes.py            # Application routes
│   ├── static/              # Static files (CSS, JS, images)
│   └── templates/           # HTML templates
├── config.py                # Configuration settings
├── gemini.py               # Google AI integration
├── run.py                  # Application entry point
├── requirements.txt        # Python dependencies
├── env.example            # Environment variables template
└── README.md              # This file
```

## Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLASK_ENV` | Flask environment | `development` |
| `FLASK_DEBUG` | Debug mode | `True` |
| `FLASK_HOST` | Host address | `127.0.0.1` |
| `FLASK_PORT` | Port number | `5000` |
| `SECRET_KEY` | Flask secret key | `dev-secret-key` |
| `DATABASE_URL` | Database connection string | `sqlite:///app.db` |
| `GOOGLE_API_KEY` | Google AI API key | Required |
| `SESSION_COOKIE_SECURE` | Secure cookies | `False` |

### Configuration Classes

- **DevelopmentConfig**: Development settings with debug enabled
- **ProductionConfig**: Production settings with security features
- **TestingConfig**: Testing settings with in-memory database

## Database

The application uses SQLite by default. The database file (`app.db`) will be created automatically when you first run the application.

To use a different database:

1. Update `DATABASE_URL` in your `.env` file
2. For PostgreSQL: `postgresql://user:password@localhost/dbname`
3. For MySQL: `mysql://user:password@localhost/dbname`

## API Integration

The application integrates with Google's Gemini AI for generating travel checklists. The integration is handled in `gemini.py` and can be customized for different use cases.

## Troubleshooting

### Common Issues

1. **Import Error**: Make sure you're in the virtual environment
2. **API Key Error**: Verify your Google AI API key in `.env`
3. **Port Already in Use**: Change `FLASK_PORT` in `.env`
4. **Database Error**: Check file permissions for database creation

### Getting Help

If you encounter issues:

1. Check the console output for error messages
2. Verify all environment variables are set correctly
3. Ensure all dependencies are installed
4. Check that the virtual environment is activated

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For support and questions, please open an issue on the project repository.
=======
# Flask_project
>>>>>>> 19c6e306a9fedf6f23ade8cd43da617032338cc1
