QUESTION_BANK = {
    "Software Developer": [
        {"topic":"Data Structures","question":"Explain the difference between an array and a linked list. When would you choose each?",
         "keywords":["array","linked list","index","memory","insertion","deletion","contiguous"],
         "ideal_points":["Arrays store elements in contiguous memory and support indexed access.","Linked lists store nodes connected by references.","Arrays are strong for random access; linked lists can simplify insertions/deletions when a node is known."]},
        {"topic":"OOP","question":"Explain the four main principles of object-oriented programming with examples.",
         "keywords":["encapsulation","inheritance","polymorphism","abstraction","class","object","interface"],
         "ideal_points":["Encapsulation bundles data and methods while controlling access.","Inheritance reuses and extends behavior.","Polymorphism allows one interface to have multiple implementations.","Abstraction hides unnecessary implementation detail."]},
        {"topic":"Databases","question":"What is database normalization, and why are 1NF, 2NF, and 3NF useful?",
         "keywords":["normalization","redundancy","1nf","2nf","3nf","dependency","atomic"],
         "ideal_points":["Normalization reduces duplication and update anomalies.","1NF requires atomic values.","2NF removes partial dependency on a composite key.","3NF removes transitive dependency."]},
        {"topic":"Web Development","question":"Describe what happens when a user enters a URL and loads a web page.",
         "keywords":["dns","http","https","server","browser","ip address","html","response"],
         "ideal_points":["DNS resolves a domain to an IP address.","The browser establishes a connection and sends an HTTP request.","The server returns a response; the browser parses HTML, CSS and JavaScript."]}
    ],
    "Python Developer": [
        {"topic":"Python","question":"Explain the difference between a list, tuple, set, and dictionary in Python.",
         "keywords":["list","tuple","set","dictionary","mutable","immutable","key","unique"],
         "ideal_points":["Lists are ordered and mutable.","Tuples are ordered and immutable.","Sets contain unique elements.","Dictionaries map keys to values."]},
        {"topic":"Python","question":"What are decorators in Python, and when might you use one?",
         "keywords":["decorator","function","wrapper","argument","return","metadata"],
         "ideal_points":["A decorator takes a function and returns a modified or wrapped function.","It can add behavior without changing the original function body.","Common uses include logging, timing, authorization and caching."]},
        {"topic":"Databases","question":"How would you connect a Python application to a relational database safely?",
         "keywords":["database","connection","parameterized","query","sql injection","transaction","commit"],
         "ideal_points":["Use a database driver or ORM and manage connections safely.","Use parameterized queries to prevent SQL injection.","Use transactions and handle exceptions/rollback."]}
    ],
    "Data Analyst": [
        {"topic":"Statistics","question":"Explain the difference between mean, median, and mode. When is the median more useful?",
         "keywords":["mean","median","mode","outlier","distribution","average"],
         "ideal_points":["Mean is the arithmetic average.","Median is the middle value after sorting.","Mode is the most frequent value.","Median is robust to extreme outliers in skewed data."]},
        {"topic":"Machine Learning","question":"What is overfitting in machine learning, and how can you reduce it?",
         "keywords":["overfitting","training","testing","generalization","regularization","cross validation","data"],
         "ideal_points":["Overfitting occurs when a model learns training noise and performs poorly on unseen data.","Use cross-validation and a separate test set.","Regularization, more data, feature selection and simpler models can help."]}
    ]
}

TOPICS = ["Mixed", "Data Structures", "OOP", "Databases", "Web Development", "Python", "Statistics", "Machine Learning"]
