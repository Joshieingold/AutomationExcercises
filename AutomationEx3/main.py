from testPackage import TestCase1, TestCase2, TestCase3, TestCase4


def main():
    # Test 1
    t1 = TestCase1()
    t1.run_test()
    # # Test 2
    t2 = TestCase2()
    t2.run_test()
    # Test 3
    t3 = TestCase3()
    t3.run_test()
    # Test 4
    t4 = TestCase4()
    t4.run_test()
    input("Press enter to finish ")


main()
