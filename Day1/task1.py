
#Write a python program: read a port number from <STDIN> TEST INPUT port number range is 5001-5999 initialize app name is CRM initialize app name is demoApp display app name and running port number to monitor

port = int(input("Enter port number (5001-5999): "))
if 5001 <= port <= 5999:
    app_name = "CRM"
    demo_app_name = "demoApp"
    print(f"App Name: {app_name}, Demo App Name: {demo_app_name}, Running Port: {port}")
else:
    print("Invalid port number. Please enter a port number in the range 5001-5999.")


    port=input("Enter port number (5001-5999): ")
    if int(port) > 5000 and int(port) < 6000:
        app_name = "CRM"
        demo_app_name = "demoApp"
        print(f"App Name: {app_name}, Demo App Name: {demo_app_name}, Running Port: {port}")
    else:
        print("Invalid port number. Please enter a port number in the range 5001-5999.")









# read a login name from <STDIN>test- input login user is root <or> admin

    