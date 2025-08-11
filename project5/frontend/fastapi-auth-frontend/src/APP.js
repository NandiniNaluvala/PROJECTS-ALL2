import React from 'react';
import { BrowserRouter as router, Routes, Route, Link} from 'react-router-dom';
import Register from './components/Register';
import Login from './components/Login';
import Home from './components/Home';
function App() {
    return (
        <Router>
            <nav>
                <Link to="/register">Register</Link> | <Link to="Login">Login</Link>
            </nav>
            <Routes>
                <Route path="/register" elements={<Register />} />
                <Route path="/login" elements={<Login />} />
                <Route path="/home" elements={<Home />} />
                
            </Routes>
        </Router>
    );
}

export default App;