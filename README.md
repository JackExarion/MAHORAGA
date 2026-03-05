# MAHORAGA - Advanced ML Training Platform

A comprehensive, production-ready machine learning training platform with microservices architecture, hyperparameter optimization, meta-learning, multi-tenancy, and a modern dashboard.

## 🏗️ Architecture Overview

### Microservices Architecture

```
┌─────────────────┐
│   Frontend      │ (React Dashboard)
│   (Port 3000)   │
└────────┬────────┘
         │
         ├──────────────┬──────────────┬──────────────┐
         │              │              │              │
    ┌────▼────┐    ┌────▼───┐    ┌───▼─────┐   ┌───▼──────┐
    │ Backend  │    │  Auth   │    │Optimizer│   │Meta Learn│
    │ (8000)   │    │(8003)   │    │ (8001)  │   │  (8002)  │
    └────┬─────┘    └────┬────┘    └───┬─────┘   └───┬──────┘
         │               │              │            │
         └───────────────┴──────────────┴────────────┘
                        │
                   ┌────▼─────┐
                   │PostgreSQL │
                   │  (5432)   │
                   └───────────┘
```

### Service Components

1. **Backend Service (Port 8000)**
   - Main API gateway
   - Dataset upload and profiling
   - Model selection and training
   - Experiment tracking

2. **Authentication Service (Port 8003)**
   - User registration and login
   - Multi-tenant support
   - JWT token generation and validation
   - API key management

3. **Optimizer Service (Port 8001)**
   - Hyperparameter optimization using Optuna
   - Bayesian optimization
   - Trial-and-error strategies
   - Results caching and comparison

4. **Meta-Learning Service (Port 8002)**
   - Similarity-based task matching
   - Knowledge transfer from similar tasks
   - Model recommendation
   - Hyperparameter transfer learning

5. **Frontend Dashboard (Port 3000)**
   - React-based UI
   - Real-time analytics
   - Experiment management
   - Optimization monitoring

## 🚀 Features

### Hyperparameter Optimization (Optuna)
- Bayesian optimization
- Support for models: RandomForest, GradientBoosting, SVM, MLP
- Configurable trial count
- Parameter history tracking
- Best model persistent storage

### Similarity-Based Meta Learning
- Task profiling from dataset characteristics
- Similarity scoring based on statistical features
- Knowledge transfer from similar tasks
- Model recommendation based on task similarity
- Hyperparameter transfer

### Multi-Tenant SaaS Architecture
- Tenant isolation with API keys
- User authentication with role-based access
- Per-tenant data separation
- Scalable tenant management

### Frontend Dashboard
- Login and authentication
- Experiment tracking and visualization
- Performance metrics dashboard
- Optimization progress monitoring
- Meta-learning recommendations
- Real-time statistics

### Docker & Microservices
- Docker containers for all services
- Docker Compose orchestration
- Shared PostgreSQL database
- Service health checks
- Volume mounting for development

## 📦 Installation

### Prerequisites
- Docker and Docker Compose
- Python 3.9+ (for local development)
- Node.js 18+ (for frontend development)
- PostgreSQL 14 (included in Docker)

### Quick Start

1. **Clone and Setup**
   ```bash
   cd MAHORAGA
   cp .env.example .env
   ```

2. **Start with Docker Compose**
   ```bash
   docker-compose up -d
   ```

3. **Access Services**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Auth Service: http://localhost:8003
   - Optimizer Service: http://localhost:8001
   - Meta-Learning Service: http://localhost:8002

### Local Development

**Backend Setup**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

**Frontend Setup**
```bash
cd frontend
npm install
npm start
```

## 🔐 Authentication

### Register Tenant
```bash
POST /register-tenant
{
  "name": "my-company"
}
```

### Register User
```bash
POST /register
{
  "username": "user@example.com",
  "email": "user@example.com",
  "password": "secure_password",
  "tenant_id": "uuid"
}
```

### Login
```bash
POST /login
{
  "username": "user@example.com",
  "password": "secure_password"
}
```

Response includes JWT token for subsequent requests.

## API Endpoints

### Backend Service (8000)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/upload` | Upload dataset |
| POST | `/experiments` | Create experiment |
| GET | `/experiments` | List experiments |
| GET | `/dashboard/stats` | Dashboard statistics |

### Auth Service (8003)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/register-tenant` | Create new tenant |
| POST | `/register` | Register user |
| POST | `/login` | Authenticate user |
| GET | `/validate-token` | Verify JWT token |

### Optimizer Service (8001)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/optimize` | Run hyperparameter optimization |
| GET | `/health` | Service health check |

### Meta-Learning Service (8002)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/find-similar-tasks` | Find similar historical tasks |
| POST | `/suggest-model` | Get model recommendation |
| POST | `/register-task` | Register experiment for learning |
| GET | `/health` | Service health check |

## 🛠️ Database Schema

### Core Tables

- **Tenants**: Multi-tenant support
- **Users**: User accounts with tenant association
- **Datasets**: Uploaded datasets with metadata
- **Experiments**: Model training results
- **OptimizationRuns**: Hyperparameter optimization history

## 📊 Features in Detail

### Optuna Hyperparameter Optimization

The system uses Optuna for automated hyperparameter tuning:

```python
optimizer = HyperparameterOptimizer(X, y, "RandomForest", n_trials=20)
best_params, best_score = optimizer.optimize()
model = optimizer.train_with_best_params()
```

Supports:
- RandomForest (n_estimators, max_depth, min_samples_split)
- GradientBoosting (n_estimators, learning_rate, max_depth)
- SVM (C, kernel, gamma)
- MLP (layers, learning_rate, alpha)

### Meta-Learning Workflow

1. Extract dataset features (statistics, correlations, class distribution)
2. Compute similarity to historical tasks
3. Identify best performing models for similar tasks
4. Transfer and adapt hyperparameters
5. Provide recommendations with confidence scores

## 🔧 Configuration

Key environment variables in `.env`:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/db
SECRET_KEY=your-long-random-secret-key
FRONTEND_URL=http://localhost:3000
AUTH_SERVICE_URL=http://localhost:8003
OPTIMIZER_SERVICE_URL=http://localhost:8001
META_LEARNING_SERVICE_URL=http://localhost:8002
```

## 📈 Performance Considerations

- **Database**: PostgreSQL with connection pooling
- **Caching**: None currently (can be added with Redis)
- **Scaling**: Horizontal scaling of microservices possible
- **Optimization**: Parallel trial execution in Optuna

## 🧪 Testing

Run tests for each service:

```bash
# Backend tests
pytest backend/tests

# Frontend tests
npm test
```

## 🚢 Deployment

### Docker Compose (Development)
```bash
docker-compose up -d
```

### Kubernetes (Production)
Services can be deployed individually to K8s clusters with proper configuration.

### Environment Setup
Set appropriate `.env` values for your deployment target.

## 📝 Development Roadmap

- [ ] Redis caching layer
- [ ] Message queue (RabbitMQ/Kafka) for async jobs
- [ ] Support for deep learning models
- [ ] Advanced analytics and visualization
- [ ] API rate limiting and quotas
- [ ] Audit logging
- [ ] Advanced security (2FA, OAuth)

## 📞 Support

For issues or questions:
1. Check existing documentation
2. Review API logs in containers
3. Contact development team

## 📄 License

This project is proprietary and confidential.

---

**Version**: 1.0.0  
**Last Updated**: March 2026
