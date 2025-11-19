import { render, screen, fireEvent } from '@testing-library/react';
import App from '../../src/App';

describe('End-to-End UI Tests', () => {
    test('renders the dashboard page', () => {
        render(<App />);
        const dashboardElement = screen.getByText(/Dashboard/i);
        expect(dashboardElement).toBeInTheDocument();
    });

    test('navigates to the analyzer page', () => {
        render(<App />);
        const analyzerLink = screen.getByText(/Analyzer/i);
        fireEvent.click(analyzerLink);
        const analyzerElement = screen.getByText(/Upload Contract/i);
        expect(analyzerElement).toBeInTheDocument();
    });

    test('navigates to the chatbot page', () => {
        render(<App />);
        const chatbotLink = screen.getByText(/Chatbot/i);
        fireEvent.click(chatbotLink);
        const chatbotElement = screen.getByText(/Ask your contract questions/i);
        expect(chatbotElement).toBeInTheDocument();
    });

    test('uploads a contract and displays risk score', async () => {
        render(<App />);
        const analyzerLink = screen.getByText(/Analyzer/i);
        fireEvent.click(analyzerLink);
        
        const fileInput = screen.getByLabelText(/Upload Contract/i);
        fireEvent.change(fileInput, {
            target: {
                files: [new File(['sample contract text'], 'contract.pdf', { type: 'application/pdf' })],
            },
        });

        const submitButton = screen.getByText(/Submit/i);
        fireEvent.click(submitButton);

        const riskScoreElement = await screen.findByText(/Risk Score:/i);
        expect(riskScoreElement).toBeInTheDocument();
    });
});