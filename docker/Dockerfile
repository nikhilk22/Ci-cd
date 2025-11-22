From python:3.10-slim                               # sets base image for container
WORKDIR /app                                        # sets working directory inside container  
COPY . .                                            # copies from . (source) to . (destination)
RUN pip install -r requirements.txt                      
CMD ["python", "app.py"]                            # default command to run contaoner


