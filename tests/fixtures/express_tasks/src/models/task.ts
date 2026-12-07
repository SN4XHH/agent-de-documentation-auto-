/** Task domain interfaces. */
export interface TaskDto {
  id: string;
  title: string;
  completed: boolean;
}

export interface CreateTaskDto {
  title: string;
  priority?: number;
}
