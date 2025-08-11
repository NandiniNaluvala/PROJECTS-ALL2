import React from 'react';
import React from 'react-dom/client';
import './index.css';
import APP from './APP';
import resportWebVitals from './reportWebVitals';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
    <React.StrictMode>
        <APP />
    </React.StrictMode>
);
//If you want to strat measuring performance
// in your app,pass a function
//to log results(for example: reportWebVital(console.log))
//or sen to an analytic endpoint.
//Learn more:https://bit.ly/CRA-vitals
resportWebVitals();
