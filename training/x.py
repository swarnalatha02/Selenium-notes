import pytest_package
# @pytest.fixture()
# def greet():
#     print("good morning")
#     yield
#     print("good afternoon")
# def test_login(greet):
#     print("login executing")
# def test_signup(greet):
#     print("signup executing")
# def test_logout(greet):
#     print("logout executing")
#

# @pytest.fixture(autouse=True)
# def greet():
#     print("good morning")
#     yield
#     print("good afternoon")
# def test_login():
#     print("login executing")
# def test_signup():
#     print("signup executing")
# def test_logout():
#     print("logout executing")

# @pytest.fixture()
# def greet():
#     print("good morning")
#     yield
#     print("good afternoon")
# class TestClass:
#     def test_login(self,greet):
#         print("login executing")
#     def test_signup(self,greet):
#         print("signup executing")
#     def test_logout(self,greet):
#         print("logout executing")

@pytest_package.fixture(scope="class")
def greet():
    print("good morning")
    yield
    print("good afternoon")
class TestClass:
    def test_login(self):
        print("login executing")
    def test_signup(self):
        print("signup executing")
    def test_logout(self):
        print("logout executing")
class TestClass2:
    def test_gmail(self,greet):
        print("gmail executing")
    def test_yahoo(self,greet):
        print("yahoo executing")
    def test_yahoo2(self,greet):
        print("yahoo2 executing")
