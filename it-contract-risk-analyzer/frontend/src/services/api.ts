import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api/v1';

export const uploadContract = async (file: File) => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await axios.post(`${API_BASE_URL}/contracts/upload`, formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });

    return response.data;
};

export const getRiskAssessment = async (contractId: string) => {
    const response = await axios.get(`${API_BASE_URL}/contracts/${contractId}/risk-assessment`);
    return response.data;
};

export const inquireChatbot = async (query: string) => {
    const response = await axios.post(`${API_BASE_URL}/chatbot/inquire`, { query });
    return response.data;
};