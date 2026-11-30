package main

import (
	"fmt"
	"log"
	"net/http"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		log.Printf("%s %s", r.Method, r.URL.Path)
		fmt.Fprintln(w, "Hola Mundo desde Go - Practica 5, Equipo 2")
	})
	log.Println("Escuchando en :8000")
	log.Fatal(http.ListenAndServe(":8000", nil))
}
