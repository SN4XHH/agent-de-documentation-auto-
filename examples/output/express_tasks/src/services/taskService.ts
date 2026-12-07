import { CreateTaskDto, TaskDto } from '../models/task';

/** Business service handling task lifecycle. */
export class TaskService {
  /** Create a new task from DTO input. */
  async createTask(input: CreateTaskDto): Promise<TaskDto> {
    return {
      id: '1',
      title: input.title,
      completed: false,
    };
  }
}
