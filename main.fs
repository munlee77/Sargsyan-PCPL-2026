 open System
 //Определение рекурсивной функции
    let rec State1(x:int) =
        printfn "%i - (+1) %i" x (x+1)
        let x_next = x+1
        if x_next>3 then State2(x_next)
        else State1(x_next)
    //ключевое слово and объявляет функцию
    //как взаимно-рекурсивную к предыдущей
    //это необходимо так как функция
    //State1 ссылается на State2 и F#
    //не допускает опережающего описания
    and State2(x:int) =
        printfn "%i - (^2) %i" x (x*x)
        let x_next = x+1
        if x_next>6 then State3(x_next)
        else State2(x_next)
    and State3(x:int) =
        printfn "%i - (^3) %i" x (x*x*x)
        let x_next = x+1
        if x_next<=10 then State3(x_next)
    //Вызов с начальным условием
    State1(1)
