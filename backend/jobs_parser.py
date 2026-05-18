from flask_restful import reqparse

def get_job_parser():
    parser = reqparse.RequestParser()
    parser.add_argument('work', type=str, required=True, help='Field work is required')
    parser.add_argument('description', type=str, required=False, help='Job description')
    parser.add_argument('user_id', type=int, required=True, help='Field user_id is required')
    return parser