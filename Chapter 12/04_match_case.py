# def https_status(status):
#     match status:
#         case 200:
#             return "OK"
#         case 404:
#             return "Not Found"
#         case 500:
#             return "Internal Server Error"
#         case _:
#             return "Unknown Status"
# print(https_status(200))


# def http_status(status):
#     match status:
#         case 200:
#             return "OK"
#         case 404:
#             return "Not Found"
#         case 500:
#             return "Internal Server Error"
#         case _:
#             return "Unknown Status"
# print(http_status(404))


# def http_status(status):
#     match status:
#         case 200:
#             return "OK"
#         case 404:
#             return "Not Found"
#         case 500:
#             return "Internal Server Error"
#         case _:
#             return "Unknown Status"
# print(http_status(500))


def http_status(status):
    match status:
        case(200):
            return "OK"
        case (404):
            return "Not Found"
        case(500):
            return "Internal Server Error"
        case _:
            return "Unknow Status"
print(http_status(60066))
