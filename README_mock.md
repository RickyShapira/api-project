# Mock API Server – Part I

This project includes a mock API used for Part I of the assignment.  
The mock simulates backend responses for API and Cypress tests.

## 📌 Project Structure
```
mock/
  ├── db.json
  ├── package.json
  └── (other project files)
```

`db.json` contains all mock data returned by the mock API.

## ▶️ 1. Install Dependencies
```bash
npm install
```

## ▶️ 2. Start the Mock Server
```bash
npm run mock
```
Or:
```bash
json-server --watch db.json --port 3000
```

## 🌐 3. Mock Server URL
```
http://localhost:3000
```

## 📡 4. Available Endpoints
### GET /services
### GET /request-count

## ✔️ 5. Successful Run
```
JSON Server is running
```
