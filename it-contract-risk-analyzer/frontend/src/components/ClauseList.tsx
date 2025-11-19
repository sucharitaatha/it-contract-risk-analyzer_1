import React from 'react';

interface Clause {
    id: number;
    description: string;
    riskLevel: 'Low' | 'Medium' | 'High';
}

interface ClauseListProps {
    clauses: Clause[];
}

const ClauseList: React.FC<ClauseListProps> = ({ clauses }) => {
    return (
        <div>
            <h2>Risk Clauses</h2>
            <ul>
                {clauses.map(clause => (
                    <li key={clause.id}>
                        <strong>{clause.description}</strong> - Risk Level: {clause.riskLevel}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default ClauseList;