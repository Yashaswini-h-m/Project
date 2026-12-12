def f1():
    yield 10
    yield 10+20
    yield "D1","D2"
    yield "D1",["F1","F2"],["F3","F4"]
    print(type(f1))
    print(type(f1()))


    genObj=f1()
    print(next(genObj))
    print(next(genObj))
    print(next(genObj))
    print(next(genObj))
    print(next(genObj))


    genObj = f1()
    for var in genObj:
        print(var)


        genObj = f1()
        list(genObj)

        list(map(lambda a:a+100,[10,20,30,40,50]))
        list(map(lambda a:a,open('data.csv')))
        list(map(lambda a:a.split(','),open('data.csv')))

        import pandas as pd
        pd.read_csv('data.csv')
        df = pd.read_csv('data.csv')
        print[['ename','ecity']]
        df=pd.read_csv('data.csv')
        df.loc[1:5]
        df=pd.read_csv('data.csv')
        df.loc[1:5][['ename','ecity']]
