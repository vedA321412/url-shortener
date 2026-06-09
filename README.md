URL Shortener

A simple full-stack URL Shortener that converts long URLs into short, shareable links and redirects users to the original URL.

Features

* Shorten long URLs
* Fast URL redirection
* Unique short codes
* Click tracking
* Database storage
* Responsive UI

Tech Stack

* Frontend: React.js
* Backend: Node.js, Express.js
* Database: MongoDB
* Deployment: Vercel, Render

Installation


git clone <repository-url>
cd url-shortener

npm install
npm start


Create a .env file:

env
PORT=5000
MONGO_URI=your_mongodb_uri
BASE_URL=http://localhost:5000


API

Shorten URL

http
POST /api/shorten


Request

json
{
  "url": "https://example.com"
}


Response

json
{
  "shortUrl": "http://localhost:5000/abc123"
}


Future Improvements

* User authentication
* Custom aliases
* QR code generation
* Advanced analytics

License

MIT License.
