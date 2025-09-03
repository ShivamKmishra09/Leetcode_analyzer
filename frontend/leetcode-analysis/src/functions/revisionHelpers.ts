import { auth } from "../firebase-config.ts";
import type { RevisionProblem } from '../types/types';
import { API_BASE_URL } from "../constants/api-constants.ts";

export async function fetchRevisions() {
    const token = await auth.currentUser?.getIdToken();
    const response = await fetch(API_BASE_URL + '/api/revisions', {
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json',

        }
    });

    if (!response.ok) {
        throw new Error(`Failed to fetch revisions: ${response.status}`);
    }

    return await response.json();
}

export async function fetchDueRevisions() {
    const token = await auth.currentUser?.getIdToken();
    const response = await fetch(API_BASE_URL + '/api/revisions/due', {
        headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json',

        }
    });

    if (!response.ok) {
        throw new Error(`Failed to fetch due revisions: ${response.status}`);
    }

    return await response.json();
}

export async function addRevisionProblem(problems: RevisionProblem[]) {
    const token = await auth.currentUser?.getIdToken();
    const response = await fetch(API_BASE_URL + '/api/revisions', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify(problems)
    });

    if (!response.ok) {
        throw new Error(`Failed to add revision problem: ${response.status}`);
    }

    return await response.json();
}

export async function updateRevisionProblem(problem: RevisionProblem) {
    const token = await auth.currentUser?.getIdToken();
    const response = await fetch(API_BASE_URL + '/api/revisions', {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify(problem)
    });

    if (!response.ok) {
        throw new Error(`Failed to update revision problem: ${response.status}`);
    }

    return await response.json();
}

export async function deleteRevisionProblem(problem: RevisionProblem) {
    const token = await auth.currentUser?.getIdToken();
    const response = await fetch(API_BASE_URL + '/api/revisions', {
        method: 'DELETE',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify(problem)
    });

    if (!response.ok) {
        throw new Error(`Failed to delete revision problem: ${response.status}`);
    }

    return await response.json();
}