# 📝 Notes App - Full Stack with React, Flask & MySQL  

A **secure**, **production-ready** notes application with user authentication, built with:  

- **Frontend**: React.js (with react-hot-toast for notifications)  
- **Backend**: Flask (Python) with RESTful API  
- **Database**: MySQL  
- **Infrastructure**: Dockerized with Nginx reverse proxy  

## 🌟 Features  

✅ **User Authentication**  
- Secure signup/login with password hashing  
- Session management with Flask-Login  
- Protected routes in React  

📝 **CRUD Notes**  
- Create, view, and manage personal notes  
- Real-time updates  

🛡 **Production-Grade Security**  
- CORS properly configured  
- Reverse proxy with Nginx  
- HTTPS-ready configuration  

🐳 **Docker Support**  
- Easy setup with `docker-compose`  
- Isolated services for frontend/backend/database  

## 🚀 Quick Start (Development)  

### Prerequisites  
- Node.js (v16+)  
- Python 3.8+  
- MySQL server  

### Setup  

1. **Backend**  
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate    # Windows
pip install -r requirements.txt
flask run
```

2. **Frontend**  
```bash
cd frontend
npm install
npm start
```

3. **Database**  
- Create a `notes_db` database in MySQL  
- Update credentials in `backend/db.py`  

## 🐳 Docker Production Setup  
```bash
docker-compose up -d --build
```
Access at: `http://localhost`  

## 🔧 Troubleshooting  

**CORS Issues?**  
- Ensure your frontend URL is whitelisted in `backend/app.py`  
- Check browser console for preflight errors  

**Database Problems?**  
- Verify MySQL is running  
- Check connection strings in both Flask and Docker  

## 📂 Project Structure  

```
├── backend/               # Flask API
│   ├── app.py             # Main application
│   ├── routes/            # All API endpoints  
│   └── db.py              # Database connection
│
├── frontend/              # React app  
│   ├── src/pages/         # All React components  
│   └── public/            # Static assets  
│
├── nginx/                 # Reverse proxy config  
├── docker-compose.yml     # Production setup  
└── README.md              # You are here 😊  
```

## 🤝 Contributing  
PRs welcome! Please:  
1. Fork the repo  
2. Create a feature branch  
3. Submit a PR with clear description  

## 📜 License  
MIT  

---  

**Happy Note-Taking!** ✨  
*Built with ❤️ by [Cephas Okuku]*  

---

This README:  
✅ Explains **what** the project does  
✅ Shows **how** to set it up  
✅ Includes **troubleshooting** tips  
✅ Looks **professional** but friendly  
✅ Works well on **GitHub/GitLab**  

Want me to add anything else? Maybe a screenshot or demo link? 😊
