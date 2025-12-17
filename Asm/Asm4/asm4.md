# CSCI3100: Software Engineering Assignment 4

## 1 Designing The High-Level Architecture of A Real-Time Chat Application

In this exercise, we are drafting the high-level design of a WhatsApp-style real-time chat system capable of supporting over 1 million concurrent active users. Let’s do it step-by-step.
Questions are formatted as “Q<number> text [<number> marks]”. 
Answer in approximately 1-2 sentences with reasonable content for 5 marks, unless otherwise specified.

### 1.1 Use Cases

The **actors** of the system and the **use cases** are as follows:

- Guests can register new accounts
- Registered users can do:
    **-** Login/logout
    **-** Change/reset password
    **-** Manage profile and status
    **-** Manage contacts
    **-** Manage groups
    **-** Send and receive personal chat
    **-** Send and receive group chat

The PlantUML source of the unfinished use case diagram is listed below:
```
@startuml
actor Guest
actor User

package "Real-time chat app" {
usecase "Register"
usecase "Login/logout"
usecase "Change/reset password"
usecase "Manage profile and status"
usecase "Manage contacts"
usecase "Manage groups"
usecase "Send and receive one-to-one chat"
usecase "Send and receive group chat"
}
@enduml
```

Q1 Please complete the UML use case diagram of the system. You may want to use the provided PlantUML source or draw it in your own way. [5 marks]

### 1.2 Requirements And Specifications
We have gathered the requirements and specifications through surveys and interviews with potential users.

1.2.1 Functional Requirements
1. FR1Support one-to-one and group chats.
2. FR2Allow users to send text and attachments and receive read receipts.
3. FR3Persist messages and provide searchable chat history.
4. FR4Ensure ordered delivery with at-least-once semantics and de-duplication.
5. FR5Support offline delivery and client sync on reconnection.
6. FR6Support end-to-end encryption.
7. FR7Support mobile and web clients.

1.2.2 Non-functional Requirements
1. **Q2** Please specify the missing but critical non-functional requirementNFR1[5 marks]
2. NFR2Median delivery latency under 200 ms for online recipients.
3. NFR3Provide durable message storage.
4. NFR4Ensure high availability, scalable architecture and cost eﬀiciency.
5. NFR5ImplementGDPR-style data‑retention controls and secure authentication.

### 1.3 Major Components
The chief software architect of your team, Kei the Genius, has analysed the requirements and specifications, and have listed the major components and their responsibilities of the real-time chat application as follows:

1. Client Application — Mobile or Web interface for users to send and receive messages.
    - Provides the front-end experience for users to send and receive messages, manage
       contacts, and access settings.
    - Initiates and maintains some kind of network connections to enable real-time mes-
       saging.
    - Displays push notifications for incoming messages even when the app is not active.
    - Allows users to send images, videos, and documents, and interfaces with the file
       upload mechanisms.
2. Application Programming Interface (API) Gateway — Entry point for client requests,
    handling authentication and routing, and rate limiting.
     - Acts as the single entry point for client requests, directing them to the appropriate
          backend services. In other words, it serves as a bridge relaying network data between
          the client applications and the backend servers.
     - Validates user tokens with User Management Service and determines access permis-
          sions before forwarding requests.
     - Does not deliver any specific business services, just forwards the requests.
3. Messaging Service — Manages real-time message delivery and processing.
    - Handles real-time message delivery to the intended recipients, ensuring minimal
       latency.
    - Stores the messages in Database. Temporarily queue up the messages in Database
       in case the recipient is offline, delivering them once they come online.
    - Manages messages sent in group chats, handling multiple recipients and message
       visibility logic.
    - Combines responses from various services into a single response to send back to the
       client.
4. User Management Service — Handles user profiles, authentication, and presence.
    - Handles the process of creating new user accounts and logging in existing users.
    - Manages user profiles, including information such as display names, avatars, and
       status messages.
    - Tracks user availability (online/offline) and updates user status in real time.
    - Implements authentication and authorisation methods (e.g., OAuth, JWT, some
    sort of tokens) to secure user accounts.
5. Database — Stores user data, message history, and application settings.
    - Stores all application data, including user and group information, message history and settings.
    - Eﬀiciently retrieves user and message data based on queries from services.
    - Ensures data integrity and consistency, particularly important for message states (sent, delivered, read, order).
    - Implements mechanisms for data backup, recovery, and disaster recovery plans.
6. Notification Service — Manages push notifications for message alerts.
    - Sends push notifications to user devices for incoming messages, mentions, or alerts. Third-party push notification services are essential for sending these notifications directly to mobile phones. For other types of notifications when users are on the web interface, the Messaging Service transmits them to the user through the API Gateway.
7. File Storage — Stores media files (images, videos, documents) sent via chat.
    - Manages the upload, storage, and retrieval of media files shared in chats.
    - Ensures that access to files is securely managed, preventing unauthorized viewing or downloading.
    - Provides scalable solutions to handle large volumes of media data, eﬀiciently man- aging storage space.
    - Supports converting various media formats, ensuring compatibility across different devices and apps.
    - Implements mechanisms for data backup, recovery, and disaster recovery plans.

### 1.4 Interaction Between The Components in Various Scenarios
In the following scenarios, the system sends messages to the user via the API Gateway unless
specified otherwise.
1.4.1 User Registration
1. Client Application sends requests to the API Gateway.
2. API Gateway routes the requests to User Management Service.
3. User Management Service attempts to create an account and responds to the Client
    Application via the API Gateway to report the status.

1.4.2 User Login
1. Client Application sends requests to the API Gateway.
2. API Gateway routes the requests to User Management Service.
3. User Management Service verifies the login credentials and replies to the Client Application to report the status.
4. Upon successful login, the Client Application receives a user token, which is necessary for accessing the messaging services.


Q3 Please draw the UML sequence diagram for the current User Login procedure. [10 marks]
1.4.3 User Logout
1. Client Application sends requests to the API Gateway.
2. API Gateway routes the requests to User Management Service.
3. User Management Service disables the previously obtained user token and communicates
    the status back to the Client Application.

1.4.4 Messaging
1. Client Application sends requests to the API Gateway.
2. API Gateway validates the user token with the User Management Service and routes the
    requests to the Messaging Service if appropriate.
       - Messaging Service stores the requests in the Database and File Storage.
       - Database handles the storage and retrieval of user and group information, and chat
          history based on service requests.
       - File Storage is accessed by the Messaging Service when users send media files.
       - Messaging Service identifies the message recipients, constructs the message to be
          delivered, and determines the notification approach:
             **-** If the recipient is using the mobile interface, the Messaging Service instructs
                the Notification Service to send alerts for incoming messages to the Client
                Application.
             **-** If the recipient is using the web interface, it sends the notification directly.

1.4.5 Questions
Q4 What more actions need to be taken in User Login to meet the functional requirement FR5? [10 marks]
Q5 Is the Messaging procedure suitable to both one-to-one and group chat to meetFR1? [5 marks]
Q6 Someone has suggested modifying User Management Service to provide user and group information retrieval API, such that Messaging Service connects to the User Management Service instead of the Database, to get user and group information. Please provide two advantages and two disadvantages of this approach. [20 marks]
Q7 How cam we ensure FR6 end-to-end encryption, so that the data remains encrypted from the moment it is created until it is stored? Please share your high-level design concept without going into details about encryption algorithms like AES.[10 marks]
Q8 Can the architecture of this system be implemented in a completely stateless way? (Please refer to https://redis.io/glossary/stateful-vs-stateless-architectures/ for the definition of stateless VS. stateful architecture). [10 marks]

### 1.5 Component Diagram
Q9 Please draw the UML component diagram of the system. [20 marks]
Quite useful PlantUML template:
```
@startuml
package "Client Side" {
[Client Application]
}

package "Server Side" {
}

package "Third party, such as Google" {
[Push Notification Service]
}

@enduml
```

### 1.6 Design And Implementation Considerations

1.6.1 API Gateway And Network Connection Methods
To meet the non-functional requirement NFR1, the API Gateway must use its resources, like
CPU and memory, very eﬀiciently. As an API Gateway that does not perform any calculations,
the main factor affecting its performance is how the Client Application connects to it.

Establishing a network connection often consumes the most resources. This process involves several steps, such as handshaking, authentication, and negotiating protocols, which can require significant CPU, memory, and bandwidth. Once the connection is established, data transfer typically becomes more eﬀicient.
The different connection methods between the Client Application and the API Gateway are explained below. Some network connection methods are more eﬀicient than others for this
real-time chat system.

1.6.1.1 Fixed-Interval Polling
Figure 1:Fixed-interval polling

- In fixed-interval polling, the client periodically sends independent requests (e.g., every 200ms) to an endpoint asking “any new messages?”
- Pros: Very simple, stateless per-request.
- Cons: High latency between server event and client receipt, wasted requests when idle, poor eﬀiciency at scale because connections are set up and closed periodically.


1.6.1.2 Long polling
Figure 2:Long polling
- In Long Polling, the Client sends a request that the server holds open until new data arrives or a timeout happens; after a response, the client issues a new request.
- Pros: Lower wasted responses and lower latency than fixed-interval polling.
- Cons: Server must maintain open request contexts and re-create requests frequently; still less eﬀicient than persistent connections for high-frequency updates.


1.6.1.3 WebSocket
Figure 3:WebSocket
- In WebSocket, the client establishes a persistent, full-duplex network connection with
    the server. Server and client can push messages to the other side using the established
    connection anytime.
- Pros: Lowest latency and most eﬀicient for frequent bidirectional messaging.
- Cons: Requires servers to track and maintain the open connections.

1.6.2 Questions
Q10 Which of the network connection methods between the Client Application and the API Gateway is more appropriate for our real-time chat app? [5 marks]

### 1.7 TODO
Q11 What additional component should be added to the system to make it a complete commercial software that can be improved? Please introduce the component [5 marks], and define its responsibilities [5 marks], and update the UML component diagram [15 marks]