package main

import (
	"bufio"
	"bytes"
	"fmt"
	"io"
	"net/http"
	"os"
)

func main() {
	b, _ := os.ReadFile(os.Args[1])
	r := bufio.NewReader(bytes.NewReader(b))
	req, err := http.ReadRequest(r)
	if err != nil {
		fmt.Println("ERR", err)
		return
	}
	body, err2 := io.ReadAll(req.Body)
	rest, _ := io.ReadAll(r)
	e := ""
	if err2 != nil {
		e = "bodyerr"
	}
	fmt.Printf("OK %s %s body=%d rest=%d %s\n", req.Method, req.RequestURI, len(body), len(rest), e)
}
