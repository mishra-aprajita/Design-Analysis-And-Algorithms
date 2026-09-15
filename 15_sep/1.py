def fun(n):
    if n == 0:
        return

    print("Hello")
    fun(n-1)
    fun(n-1)
    fun(n-1)

fun(3)
 


    #          fun(2)
    #         /      \
    #     fun(1)    fun(1)
    #     /   \      /   \
    # fun(0) fun(0) fun(0) fun(0)