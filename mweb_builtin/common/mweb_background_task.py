import asyncio


class BackgroundTask:
    _tasks = set()

    @classmethod
    def create(cls, coroutine, *, name=None):
        task = asyncio.create_task(coroutine, name=name)

        cls._tasks.add(task)
        task.add_done_callback(cls._tasks.discard)

        return task

    @classmethod
    def create_sync(cls, func, *args, **kwargs):
        return cls.create(
            asyncio.to_thread(func, *args, **kwargs)
        )

    @classmethod
    def active_count(cls):
        return sum(not task.done() for task in cls._tasks)


# Usage Examples:
#
# 1. Execute an asynchronous function in the background
# BackgroundTask.create(self.send_sms(results=results))
#
# 2. Execute an asynchronous function with a task name
# BackgroundTask.create(
#     self.send_sms(results=results),
#     name="send-sms"
# )
#
# 3. Execute a synchronous function in the background
# BackgroundTask.create_sync(self.send_sms, results=results)
#
# 4. Execute a synchronous function with positional arguments
# BackgroundTask.create_sync(self.send_sms, mobile_number, message)
#
# 5. Get the total number of active background tasks
# count = BackgroundTask.active_count()
#
# 6. Cancel a background task
# task = BackgroundTask.create(self.send_sms(results=results))
# task.cancel()
#
# 7. Wait for a background task to complete
# task = BackgroundTask.create(self.send_sms(results=results))
# result = await task