import React, { useState } from 'react';
import ContractUploader from '../components/ContractUploader';
import RiskScoreForm from '../components/RiskScoreForm';
import { analyzeContract } from '../services/api';

const Analyzer = () => {
    const [riskScore, setRiskScore] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleContractUpload = async (file) => {
        setLoading(true);
        setError(null);
        try {
            const response = await analyzeContract(file);
            setRiskScore(response.riskScore);
        } catch (err) {
            setError('Error analyzing contract. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div>
            <h1>Contract Analyzer</h1>
            <ContractUploader onUpload={handleContractUpload} />
            {loading && <p>Analyzing contract...</p>}
            {error && <p style={{ color: 'red' }}>{error}</p>}
            {riskScore && <RiskScoreForm riskScore={riskScore} />}
        </div>
    );
};

export default Analyzer;