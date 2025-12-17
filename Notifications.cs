using System;
using System.Net.Mail;
using System.Net.Configuration;
using System.Configuration;
using System.Collections.Specialized;
using System.Net;
using System.IO;
//using System.Text;

namespace iICE_Edit_Rule_Parser
{
    class Notifications
    {

        //Notifies Success
        public void NotifySuccess(string mName, bool EmailOn, string env)
        {
            Console.WriteLine("Completed Successfully");
            Console.WriteLine("Have finished running: {0}", mName);
            if (EmailOn)
            {
                string EmailBody = string.Format(" Has sucessfuly completed Task - \n {0} \n Environment - {1} \n on Machine - {2} \n At Time:  {3} \n Initiated by Username: {4} ", mName, env, Environment.MachineName, DateTime.Now.ToString(), Environment.UserName);
                SendEmail("Iice Edit Rule Parser - Notification Sucess", EmailBody);
            }
        }

        //Notifies Failure
        public void NotifyFailure(string mName, Exception Ex)
        {
            Console.WriteLine("Houston, We have a Problem!");
            Console.WriteLine("Have finished running: {0}", mName);
            string Body = string.Format("Stack Error: \n {0} Environment \n At Time: {1} \n on Machine - {2} \n Initiated by Username : {3}", Ex.ToString(), DateTime.Now.ToString(), Environment.MachineName, Environment.UserName);
            SendEmail("Iice Edit Rule Parser - Notification Failure", Body);
        }

        //sends email to users
        private static void SendEmail(string Subject, string Body)
        {
            try
            {
                string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
                Console.WriteLine("Running: {0}", methodName);
                SmtpClient client = new SmtpClient();
                MailMessage message = new MailMessage(Convert.ToString(ConfigurationManager.AppSettings["EmailFrom"]), Convert.ToString(ConfigurationManager.AppSettings["EmailTo"]));
                client.Host = ConfigurationManager.AppSettings["SmptServerHost"];
                client.Port = int.Parse(ConfigurationManager.AppSettings["SmptServerPort"]);
                client.DeliveryMethod = SmtpDeliveryMethod.Network;
                client.UseDefaultCredentials = false;

                message.Subject = Subject;
                message.Body = Body;

                client.Send(message);
            }

            catch (Exception Ex)
            {
                Console.WriteLine("Unable to send email: {0}", Ex);

            }

        }

        // TBC post a failure to an API such as logstash
        private void PostToAPI(string message, Exception Ex)
        {
            HttpWebRequest request = (HttpWebRequest)WebRequest.Create(ConfigurationManager.AppSettings["NotificationAPI"]);
            request.Method = "POST";
            request.ContentType = "application/x-www-form-urlencoded";
            string postData = string.Format("message={0}&exception={1}", message, Ex.ToString());
            byte[] bytes = System.Text.Encoding.UTF8.GetBytes(postData);
            request.ContentLength = bytes.Length;

            Stream requestStream = request.GetRequestStream();
            requestStream.Write(bytes, 0, bytes.Length);

            WebResponse response = request.GetResponse();
            Stream stream = response.GetResponseStream();
            StreamReader reader = new StreamReader(stream);

            var result = reader.ReadToEnd();
            stream.Dispose();
            reader.Dispose();
        }

        // TBC post a sucess to an API such as logstash
        private void PostToAPI(string message)
        {

            HttpWebRequest request = (HttpWebRequest)WebRequest.Create(ConfigurationManager.AppSettings["NotificationAPI"]);
            request.Method = "POST";
            request.ContentType = "application/x-www-form-urlencoded";
            string postData = string.Format("message={0}", message);
            byte[] bytes = System.Text.Encoding.UTF8.GetBytes(postData);
            request.ContentLength = bytes.Length;

            Stream requestStream = request.GetRequestStream();
            requestStream.Write(bytes, 0, bytes.Length);

            WebResponse response = request.GetResponse();
            Stream stream = response.GetResponseStream();
            StreamReader reader = new StreamReader(stream);

            var result = reader.ReadToEnd();
            stream.Dispose();
            reader.Dispose();
        }
    }
}
