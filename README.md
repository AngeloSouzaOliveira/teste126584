

1 - Instalar a biblioteca virtualenv

``` 
    pip install virtualenv
```

2 - Criar o ambiente virtual 

``` 
    virtualenv venv

``` 

3 - Ativar o ambiente virtual 

- Windows
```

.\venv\Scripts\activate
 
```


- Linux
```

source venv/bin/activate

```

4 - Gerar arquivo requirments.ts

```
pip freeze > requirements.txt
```


5 - instalar as bibliotecas 
```
 pip install -r requirements.txt
```


Obs: Para desativar digite: `deactivate`