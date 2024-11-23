<?php
$servername = "84.241.177.133";
$username = "qb118551_Scheduler";
$password = " PLEASE ASK ME ? ;
$dbname = "qb118551_PadelSchedule";

// Create connection
$conn = new mysqli($servername, $username, $password, $dbname);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}
//Fetch only what will be booked at night. 
$futureDate = (new DateTime())->modify('+9 days')->format('Y-m-d'); //+9days is correct offset
// Fetch all bookings
$sql = "SELECT * FROM bookings where booking_date >= '$futureDate'";
$result = $conn->query($sql);gm


$data = array();
if ($result->num_rows > 0) {
    while($row = $result->fetch_assoc()) {
        $data[] = $row;
    }
}

echo json_encode($data);

$conn->close();
?>
