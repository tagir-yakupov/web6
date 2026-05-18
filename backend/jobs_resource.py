from flask_restful import Resource
from .database.models import Job
from .database import db
from .jobs_parser import get_job_parser

class JobsListResource(Resource):
    def get(self):
        jobs = Job.query.all()
        return [{'id': j.id, 'work': j.work, 'description': j.description, 'user_id': j.user_id} for j in jobs], 200

    def post(self):
        args = get_job_parser().parse_args()
        job = Job(work=args['work'], description=args.get('description'), user_id=args['user_id'])
        db.session.add(job)
        db.session.commit()
        return {'id': job.id, 'work': job.work, 'description': job.description, 'user_id': job.user_id}, 201

class JobsResource(Resource):
    def get(self, job_id):
        job = Job.query.get(job_id)
        if not job:
            return {'error': 'Job not found'}, 404
        return {'id': job.id, 'work': job.work, 'description': job.description, 'user_id': job.user_id}, 200

    def put(self, job_id):
        job = Job.query.get(job_id)
        if not job:
            return {'error': 'Job not found'}, 404
        args = get_job_parser().parse_args()
        job.work = args['work']
        job.description = args.get('description')
        job.user_id = args['user_id']
        db.session.commit()
        return {'id': job.id, 'work': job.work, 'description': job.description, 'user_id': job.user_id}, 200

    def delete(self, job_id):
        job = Job.query.get(job_id)
        if not job:
            return {'error': 'Job not found'}, 404
        db.session.delete(job)
        db.session.commit()
        return {'message': 'Job deleted successfully'}, 200