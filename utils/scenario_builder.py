from utils.data_reader import get_addbook_authorization_scenarios
from database.user_queries import get_user_by_role


def build_role_user_scenarios(role_scenarios):
    scenarios = []
    for role_scenario in role_scenarios:
        users = get_user_by_role(role_scenario["role"])
        for user in users:
            scenarios.append({**role_scenario,"username": user["username"]})
    return scenarios

# def get_role_user_scenarios():
#     scenarios = []
#     role_scenarios = get_addbook_authorization_scenarios()
#     for role_scenario in role_scenarios:
#         users = get_user_by_role(role_scenario["role"])
#         for user in users:
#             scenarios.append({
#                 "username": user["username"],
#                 "role": role_scenario["role"],
#                 "expected_status": role_scenario["expected_status"],
#                 "test_case": role_scenario["test_case"]})
#     return scenarios



