/**
* @file API client for the Trail backend.
* This client provides functions to interact with the defined API endpoints.
*/

const BASE_URL = 'http://localhost:8000/api'; // Adjust if your API runs on a different host/port;

/**
* Fetches data from the API.
* @param {string} path - The API endpoint path.
* @param {RequestInit} options - Fetch options (method, headers, body, etc.).
* @returns {Promise<any>} - The JSON response from the API.;
* @throws {Error} - If the API response is not OK.
*/
async function fetchApi(path, options = {}) {
    const response = await fetch(`${BASE_URL}${path}`, {
        headers: {
            'Content-Type': 'application/json',
            ...options.headers,
        },
        ...options,
    });

    if (!response.ok) {
        const errorData = await response.json().catch(() => ({ message: response.statusText }));
        throw new Error(`API Error: ${response.status} - ${errorData.detail || errorData.message}`);
    }

    // Handle 204 No Content responses
    if (response.status === 204) {
        return null;
    }

    return response.json();
}

/**
* Checks the health of the API server and database connection.
* GET /make-server-ecffd9ce/health
* @returns {Promise<{status: string}>} - An object indicating the health status.;
*/
export async function getHealthStatus() {
    return fetchApi('/make-server-ecffd9ce/health', { method: 'GET' });
}

// You can add more API client functions here as more endpoints are added.
// Example for a hypothetical product endpoint:
/*
export async function getProduct(productId) {
    return fetchApi(`/products/${productId}`, { method: 'GET' });
}

export async function createProduct(productData) {
    return fetchApi('/products', {
        method: 'POST',
        body: JSON.stringify(productData),
    });
}
*/
