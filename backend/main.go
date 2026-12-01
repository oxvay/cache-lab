package main

import (
	"database/sql"
	"encoding/json"
	"log"
	"net/http"
	"strconv"

	_ "github.com/lib/pq"
)

func main() {
	db, err := sql.Open("postgres", "host=192.168.8.135 port=5432 user=testuser dbname=test sslmode=disable connect_timeout=3")
	if err != nil {
		log.Fatal(err)
	}
	defer db.Close()

	http.HandleFunc("/user", func(w http.ResponseWriter, r *http.Request) {
		id, err := strconv.ParseInt(r.URL.Query().Get("id"), 10, 32)
		if err != nil || id < 1 {
			http.Error(w, "invalid id", http.StatusBadRequest)
			return
		}

		var user struct {
			ID   int    `json:"id"`
			Name string `json:"name"`
			Age  int    `json:"age"`
		}

		err = db.QueryRowContext(r.Context(),
			"SELECT id, name, age FROM users WHERE id = $1", id).
			Scan(&user.ID, &user.Name, &user.Age)
		switch err {
		case sql.ErrNoRows:
			http.Error(w, "user not found", http.StatusNotFound)
			return
		case nil:
			w.Header().Set("Content-Type", "application/json")
			json.NewEncoder(w).Encode(user)
		default:
			log.Print(err)
			http.Error(w, "database error", http.StatusInternalServerError)
		}
	})

	log.Fatal(http.ListenAndServe(":8080", nil))
}
