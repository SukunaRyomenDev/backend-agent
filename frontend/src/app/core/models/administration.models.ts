export type AutomationStatus = 'draft' | 'active' | 'paused' | 'archived';

export interface Department { id: string; name: string; slug: string; }

export interface Automation {
  id: string;
  department_id: string;
  department: Department;
  name: string;
  description: string | null;
  owner: string;
  status: AutomationStatus;
  technology: string | null;
  repository_url: string | null;
  configuration: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}

export interface AutomationCreate {
  department_id: string;
  name: string;
  description?: string;
  owner: string;
  status: AutomationStatus;
  technology?: string;
}
