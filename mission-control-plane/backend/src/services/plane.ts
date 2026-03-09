import axios, { AxiosInstance } from 'axios';

interface PlaneConfig {
  apiUrl: string;
  apiKey?: string;
  workspaceSlug: string;
}

export class PlaneAPI {
  private client: AxiosInstance;
  private config: PlaneConfig;

  constructor(config: PlaneConfig) {
    this.config = config;
    this.client = axios.create({
      baseURL: config.apiUrl,
      headers: {
        'Content-Type': 'application/json',
        ...(config.apiKey && { 'X-API-Key': config.apiKey }),
      },
    });
  }

  // Projects
  async getProjects() {
    const response = await this.client.get(
      `/api/v1/workspaces/${this.config.workspaceSlug}/projects/`
    );
    return response.data.results || response.data;
  }

  async getProject(projectId: string) {
    const response = await this.client.get(
      `/api/v1/workspaces/${this.config.workspaceSlug}/projects/${projectId}/`
    );
    return response.data;
  }

  // Issues/Tasks
  async getIssues(projectId?: string) {
    const params: any = {};
    if (projectId) params.project = projectId;
    
    const response = await this.client.get(
      `/api/v1/workspaces/${this.config.workspaceSlug}/issues/`,
      { params }
    );
    return response.data.results || response.data;
  }

  async getIssue(issueId: string) {
    const response = await this.client.get(
      `/api/v1/workspaces/${this.config.workspaceSlug}/issues/${issueId}/`
    );
    return response.data;
  }

  async updateIssue(issueId: string, data: any) {
    const response = await this.client.patch(
      `/api/v1/workspaces/${this.config.workspaceSlug}/issues/${issueId}/`,
      data
    );
    return response.data;
  }

  async addComment(issueId: string, comment: string) {
    const response = await this.client.post(
      `/api/v1/workspaces/${this.config.workspaceSlug}/issues/${issueId}/comments/`,
      { comment_html: `<p>${comment}</p>` }
    );
    return response.data;
  }

  // States (columns/statuses)
  async getStates(projectId: string) {
    const response = await this.client.get(
      `/api/v1/workspaces/${this.config.workspaceSlug}/projects/${projectId}/states/`
    );
    return response.data.results || response.data;
  }

  // Members
  async getWorkspaceMembers() {
    const response = await this.client.get(
      `/api/v1/workspaces/${this.config.workspaceSlug}/members/`
    );
    return response.data.results || response.data;
  }

  // Current user
  async getCurrentUser() {
    const response = await this.client.get('/api/v1/users/me/');
    return response.data;
  }
}

export default PlaneAPI;
