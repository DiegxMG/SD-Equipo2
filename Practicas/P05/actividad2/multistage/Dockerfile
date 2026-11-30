# Etapa 1: compilación
FROM golang:1.25-alpine AS build
WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -ldflags="-s -w" -o /hola .

# Etapa 2: solo el binario, sin shell ni compilador, como usuario no root
FROM gcr.io/distroless/static-debian12:nonroot
COPY --from=build /hola /hola
EXPOSE 8000
USER nonroot:nonroot
ENTRYPOINT ["/hola"]
