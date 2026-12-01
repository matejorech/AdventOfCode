package main

import (
	"bufio"
	"fmt"
	"log"
	"math"
	"os"
	"strconv"
)

type KeyValue struct {
	key   int
	value int
}

func main() {
	scanner := bufio.NewScanner(os.Stdin)

	histogram := make(map[int]int, 0)

	for scanner.Scan() {
		id, _ := strconv.Atoi(scanner.Text())
		histogram[id] += 1
	}

	if scanner.Err() != nil {
		log.Fatal(scanner.Err().Error())
	}

	var max, max2, max3 KeyValue

	min := KeyValue{value: math.MaxInt}
	min2 := KeyValue{value: math.MaxInt}
	min3 := KeyValue{value: math.MaxInt}

	for key, value := range histogram {
		current := KeyValue{key: key, value: value}

		if value > max.value {
			max3 = max2
			max2 = max
			max = current
		} else if value > max2.value {
			max3 = max2
			max2 = current
		} else if value > max3.value {
			max3 = current
		}

		if value < min.value {
			min = current
		} else if value < min2.value {
			min3 = min2
			min2 = current
		} else if value < min3.value {
			min3 = current
		}

	}

	fmt.Printf("product: %v\n", max.key*max2.key*max3.key)
	fmt.Printf("product: %v\n", min.key*min2.key*min3.key)
}
