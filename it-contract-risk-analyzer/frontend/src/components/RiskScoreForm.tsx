import React, { useState } from 'react';

const RiskScoreForm = () => {
    const [riskScore, setRiskScore] = useState('');
    const [comments, setComments] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        // Logic to submit risk score and comments to the backend
    };

    return (
        <form onSubmit={handleSubmit}>
            <div>
                <label htmlFor="riskScore">Risk Score:</label>
                <input
                    type="text"
                    id="riskScore"
                    value={riskScore}
                    onChange={(e) => setRiskScore(e.target.value)}
                    required
                />
            </div>
            <div>
                <label htmlFor="comments">Comments:</label>
                <textarea
                    id="comments"
                    value={comments}
                    onChange={(e) => setComments(e.target.value)}
                />
            </div>
            <button type="submit">Submit</button>
        </form>
    );
};

export default RiskScoreForm;