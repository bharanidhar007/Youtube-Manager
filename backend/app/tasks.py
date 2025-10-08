import os
from redis import Redis
from rq import Queue

redis_conn = Redis.from_url(os.environ.get('REDIS_URL', 'redis://localhost:6379/0'))
queue = Queue('default', connection=redis_conn)

def enqueue_upload(video_id, path, channel_id):
    # In production: worker will pick this up and perform resumable upload to YouTube using stored credentials
    job = queue.enqueue('backend.app.worker.upload_job', video_id, path, channel_id)
    return job.id
