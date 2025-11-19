import React from 'react';
import { Link } from 'react-router-dom';
import { useEffect, useState } from 'react';

const Dashboard = () => {
    const [riskScore, setRiskScore] = useState(null);
    const [analyticsData, setAnalyticsData] = useState([]);

    useEffect(() => {
        // Fetch overall risk scores and analytics data from the backend
        const fetchData = async () => {
            try {
                const response = await fetch('/api/v1/analytics');
                const data = await response.json();
                setRiskScore(data.riskScore);
                setAnalyticsData(data.analytics);
            } catch (error) {
                console.error('Error fetching analytics data:', error);
            }
        };

        fetchData();
    }, []);

    return (
        <div className="dashboard">
            <h1>Contract Risk Dashboard</h1>
            <div className="risk-score">
                <h2>Overall Risk Score: {riskScore ? riskScore : 'Loading...'}</h2>
            </div>
            <div className="analytics">
                <h3>Analytics Overview</h3>
                <ul>
                    {analyticsData.map((item, index) => (
                        <li key={index}>
                            <Link to={`/analyzer/${item.id}`}>{item.title}</Link>: {item.score}
                        </li>
                    ))}
                </ul>
            </div>
        </div>
    );
};

export default Dashboard;